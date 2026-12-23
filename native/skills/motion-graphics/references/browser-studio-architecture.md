# ChatGPT motion-graphics production architecture

## Purpose
This is the internal production architecture used by the ChatGPT motion-graphics Skill. It is not a specification for a standalone editor or app. For each request, create only the browser composition and controls needed for that particular video. Reuse code patterns where helpful, but do not build a persistent editor UI unless the user explicitly requests one.

## Production pipeline
1. Creative brief and verified fact/asset inventory.
2. Story concept, beat sheet and shot list.
3. Three.js scene and camera choreography.
4. HTML/CSS/SVG typography and graphic overlays.
5. Timeline clock and deterministic animation functions.
6. Web Audio sound effects and synchronization.
7. Browser preview and capability detection.
8. User-initiated local recording/export.
9. Inspection of the actual exported media and delivery of source/assets.

## Scene graph
Use Three.js for 3D geometry, materials, lighting, cameras, particles and animation. Use HTML/SVG/Canvas for crisp 2D typography, UI, shapes and overlays. Compose them in a single visual story with deliberate z-order, coordinate systems and mobile-safe layout.

## Timeline and deterministic clock
The timeline is the source of truth:
- timeline time is in seconds;
- animated properties should be functions of time, not dependent on prior frames;
- keyframes support linear, cubic Bezier, spring and step interpolation;
- preview can play, pause, scrub and jump to exact frames;
- rendering a frame at time t should not depend on earlier frames;
- transitions have explicit in/out ranges and easing.

For a short ad, this can be a small authored timeline in code. Do not implement a general-purpose timeline editor unless explicitly requested.

## Motion and camera
Use camera tracks and object tracks for position, rotation, scale, focal length/FOV, target and easing. Prefer camera splines and readable staging. Build anticipation, impact and settle into motion. Reusable motion patterns should remain editable rather than opaque presets.

## Renderer
- Three.js WebGLRenderer is the compatibility default.
- Feature-detect WebGPU and use WebGPURenderer only where supported and appropriate.
- Retain a working WebGL 2 fallback.
- Use TSL/node materials for WebGPU-specific shaders; do not assume legacy ShaderMaterial and EffectComposer compatibility with WebGPURenderer.
- Keep typography in DOM/SVG overlays where possible.
- Control GPU load with render scale, pixel ratio, geometry, texture sizes, particles and post-processing.

## Audio
Use Web Audio API or Three.js Audio for original sound design, timing, fades and mix. Audio playback and capture may require a direct user gesture. Verify that an audio track actually enters the recorded output. Use user-provided audio, original synthesized/recorded sound, or public-domain/CC0 audio with verified licensing.

## Export
- Prefer a user-initiated MediaRecorder capture of canvas.captureStream() plus optional Web Audio audio stream.
- Detect actual supported MIME types at runtime; do not promise MP4 if the browser only supports WebM.
- WebCodecs is an optional advanced path where exposed by the environment. It is not universally available.
- Browser MediaRecorder commonly records in real time; do not promise frame-accurate offline export unless that capability is actually implemented and verified.
- Keep export local. Do not upload private footage, assets or projects to third-party services.

## Security
Follow [research and security audit](research-and-security-audit.md). Treat project JSON, SVG, images, fonts, GLTF/GLB/OBJ and audio as untrusted. Do not execute arbitrary imported JavaScript or fetch external URLs embedded in imported projects by default. Keep assets local and validate format, size and references.

## Performance
Aim for responsive previews on the user's actual browser/GPU, but do not guarantee frame rates without profiling. Provide a reduced-quality preview path. Keep final output resolution separate from the preview resolution.

## TOMMYY.WEB creative preset
Use the brand preset in the main Skill. For a website showcase, use genuine supplied screenshots and approved claims. Never fabricate customer outcomes or pretend illustrative UI is a completed client project.
