# Browser studio architecture

## Product direction
A browser-first creative editor that a user opens as a normal website. No desktop app installation, no account, no paid credits and no cloud rendering. Projects and media remain in the browser's local storage unless the user exports them.

## Core modules

### 1. Project document
Versioned JSON document:
- project metadata and export settings;
- ordered scenes;
- 2D layers (text, shape, image, vector);
- 3D layers (mesh, light, camera, text);
- keyframes, easing curves and scene transitions;
- audio clips and timing metadata;
- asset manifest with type, size, hash and local/embedded storage reference.

Do not store executable source in project documents. Imported JSON must be schema-validated before it reaches editor state.

### 2. Scene graph
Use Three.js for 3D. Use HTML/SVG/Canvas layers for typography and 2D graphics. A compositor maps all visual layers into a single composition output. Define z-order and coordinate spaces explicitly. 2D/3D should be composable in the same scene even if the first milestone supports only a subset.

### 3. Timeline and deterministic clock
The timeline is the source of truth:
- timeline time is in seconds;
- all animated properties are pure functions of time;
- keyframes support linear, cubic Bezier, spring and step interpolation;
- the preview clock can play, pause, scrub and jump to exact frames;
- rendering a frame at time t must not depend on prior frames;
- transitions use explicit in/out ranges and deterministic easing.

This enables repeatable previews, scrubbing, thumbnails and export.

### 4. Camera and motion system
Use camera tracks and object tracks with position, rotation, scale, focal length/FOV, target and easing. Support reusable motion presets as editable keyframes rather than opaque effects. Use curves for camera paths and preserve a safe composition frame.

### 5. Browser renderer
- Three.js WebGPURenderer is the preferred modern path where its feature set and browser support are suitable.
- Retain a tested WebGL 2 fallback.
- Use TSL/node materials for WebGPU-only shader work; do not assume legacy ShaderMaterial and EffectComposer compatibility with WebGPURenderer.
- Keep typography and UI text in DOM/SVG overlays where possible for crispness and accessibility.
- Use render scale, pixel ratio and post-processing quality tiers to control GPU load.

### 6. Export
First milestone: user-initiated MediaRecorder capture of canvas.captureStream() plus optional Web Audio audio stream. Detect supported MIME types. Do not promise MP4 if browser only supports WebM.
Advanced milestone: frame-accurate WebCodecs export where supported, with a fallback and clear browser compatibility messaging. Preserve project frame rate and duration; test audio/video timestamps.
Export must be local and must not upload media.

### 7. Persistence
IndexedDB for projects and binary assets. Local autosave with visible state, undo/redo and recoverable backups. No telemetry or remote project sync by default. Provide JSON project export/import and a full media bundle.

## Editor layout
- Left rail: select, text, shapes, images, 3D primitives, camera, lights, assets.
- Center: composition preview with safe-area overlays and playback.
- Right inspector: transform, typography, material, camera, lighting and animation controls.
- Bottom: scene strip and timeline with tracks, keyframes, snapping, zoom and playhead.
- Top bar: project title, undo/redo, aspect ratio, preview quality, save state and export.

## Milestones
1. **MVP:** browser shell, project JSON schema, Three.js stage, text/shape layers, timeline scrub/play, local save/load, browser video recording.
2. **Motion system:** keyframes, easing curves, camera paths, scene transitions, reusable presets.
3. **3D production:** materials, lights, shadows, model import with strict sanitization, depth and post-processing.
4. **Compositing:** 2D/3D layer composition, masks, blend modes, typography overlays and audio timeline.
5. **Export quality:** deterministic frame pipeline, WebCodecs where supported, export QA, project packaging.
6. **Creative templates:** TOMMYY.WEB launch ad, website showcase, product reveal, offer ad and service explainer.

## Performance targets
Aim for responsive editing at 30–60 fps on modern desktop GPUs, but do not guarantee this without profiling. Provide low/medium/high quality preview tiers and cap texture/particle counts. The export path can run slower than real time when a supported deterministic frame encoder is available.
