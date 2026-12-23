# Research and security review — browser motion studio

Review date: 2026-12-23
Scope: public repositories and source files inspected for design/architecture inspiration. This is a focused static review, not a complete malware scan, independent penetration test, reproducible build or software supply-chain attestation.

## Sources reviewed

### Official Anthropic Skills
- Repository: https://github.com/anthropics/skills
- Official organization is GitHub-verified.
- Inspected `skills/algorithmic-art/SKILL.md` and `skills/canvas-design/SKILL.md`.
- Useful practices: original algorithmic visual concepts, seeded procedural systems, parameterized exploration, a clear separation between creative philosophy and executable artifact, and explicit avoidance of copying artists' work.
- Anthropic's own security guidance warns that Skills can introduce vulnerabilities or exfiltration instructions. Audit all files, bundled code, dependencies and external network references before use.
- Decision: adopt the creative brief / philosophy separation and procedural-art evaluation patterns. Do not copy the Anthropic Skill text or scripts wholesale.

### MyMotionStudio
- Repository: https://github.com/rodolphe37/my-motion-studio
- License file inspected: MIT.
- Inspected README, package.json, package-lock.json, Vite config, CI workflow, project import UI, 3D model import path, Canvas3D, local DB and export code excerpts.
- Useful product patterns: local IndexedDB projects, 2D/3D scene modes, keyframes, easing, scene transitions, camera/light layers, editable project JSON and client-side export.
- CI workflow pins GitHub Actions by commit SHA and defaults to least-privilege read-only contents permissions. The production deploy job uses repository secrets, as expected.
- Package manifest and lockfile root versions appeared inconsistent in the inspected snapshot: package.json 0.4.1 versus package-lock root 0.4.0. Reconcile before relying on a reproducible dependency install.
- No SECURITY.md was found at repository root in the inspected ref.
- Import finding: ProjectsPage parses imported JSON and writes it to IndexedDB without visible schema validation or resource bounds in the inspected handler. This is a robustness/security gap for untrusted project files.
- Model-import finding: imported GLTF/GLB/OBJ files are read as data URLs and later passed to Three.js loaders. Imported project data can carry layer source values. Validate data URLs, MIME types, file sizes, layer schema and external resource references before loading. Do not load arbitrary URLs from imported project files.
- The visible code search found no `eval(`, `XMLHttpRequest`, `postMessage` or `dangerouslySetInnerHTML` hits in the searched source excerpts. This is not proof that the full repository is malware-free.
- Decision: use as a feature and UX reference, not as a code dependency or a trusted binary. Do not import its source wholesale.

### Motionity by Alyssa X
- Repository: https://github.com/alyssaxuu/motionity
- README and MIT license claim inspected.
- Useful patterns: keyframe/easing UI, masking, filters, trimming, text animation, audio support and asset workflow.
- The expected package manifest was not found at the checked repository path. Do not assume the public repository is a current, reproducible build or use its hosted website as proof of source safety.
- Decision: UX inspiration only; no code import until a full source and dependency review is completed.

### Theatre.js
- Repository: https://github.com/theatre-js/theatre
- Package metadata and README inspected; Apache-2.0 is declared in the inspected repository snapshot.
- Useful patterns: detailed keyframe choreography for Three.js and HTML/SVG.
- README notes that the 1.0 development work had temporarily moved to a private repository at the time represented by the checked snapshot. Public repository status may lag the newest development.
- Decision: use the animation model as inspiration; do not make it a required runtime dependency until current release, browser compatibility, licence and maintenance are re-verified.

### givemotion
- Repository: https://github.com/givemotion/givemotion
- package.json and SECURITY.md inspected; MIT declared.
- SECURITY.md explicitly treats a composition as executable code and recommends container/VM isolation for untrusted compositions. It also documents network access and local filesystem/symlink risks.
- Standard render path relies on headless Chrome and FFmpeg; this conflicts with the user's no-installed-app requirement.
- Decision: adopt its threat-model lesson that HTML/JS compositions are code. Do not use its CLI/render pipeline in the browser-only product.

## Security conclusions

### What is established
- No malware was identified in the limited files and excerpts inspected.
- No full repository scan, package install, dependency audit, static-analysis run, dynamic sandbox test or browser penetration test was performed.
- A clean GitHub repository, MIT licence, stars, CI badge or verified publisher identity does not prove that every release or dependency is safe.
- The browser app must treat imported projects, images, fonts, SVGs, GLTF/GLB/OBJ models and user-authored scripts as untrusted input.

### Mandatory safeguards for our studio
1. No arbitrary JavaScript execution from imported projects. No eval, Function constructor, dynamic script injection or user project scripts in the main editor origin.
2. Strict project schema validation with versioning, allowlisted layer types/properties, finite numeric ranges, bounded scene/layer/keyframe counts and maximum import size.
3. Reject unknown or unexpected keys where possible. Do not spread imported objects into live application state.
4. Only permit local Blob URLs or validated embedded data for image/model assets by default. Never silently fetch external URLs embedded in a project.
5. For SVG, sanitize and preferably rasterize in a sandboxed isolated document; reject scripts, event-handler attributes, foreignObject, external references and dangerous URL schemes.
6. Treat GLTF/GLB as untrusted data. Enforce file-size, texture-size, mesh-count, animation-count and decompression bounds. Disable or reject external buffer/image URIs unless the user explicitly imports each referenced asset locally.
7. Do not execute uploaded HTML/JS compositions in the editor origin. If a live code preview is ever added, isolate it in a sandboxed iframe with no same-origin privilege, no top navigation, no downloads, no popups and no network by default.
8. Keep projects local in IndexedDB. No analytics, telemetry, account, cloud sync or external upload by default.
9. Use a restrictive Content Security Policy. Pin third-party browser libraries and prefer self-hosted static assets once deployment exists. Do not add broad `unsafe-eval`, wildcard network permissions or arbitrary script origins.
10. Avoid service-worker auto-update surprises. Version the app shell and data migrations; provide recoverable backups before destructive migrations.
11. Use dependency lockfiles, integrity hashes, SBOM, licence inventory, vulnerability scanning and reproducible builds in CI.
12. Pin GitHub Actions by full commit SHA; keep workflow permissions least-privilege; never expose deployment secrets to untrusted pull-request code.
13. Never install packages or run untrusted scripts just to inspect a project. Use static review first and a disposable sandbox for any dynamic testing.
14. Make export a user-initiated browser action. Do not send project data to remote render APIs.

## Status language
Use exactly these distinctions in reports:
- `No suspicious behavior observed in inspected scope` — limited static review only.
- `Static review passed for listed files` — file-by-file review with recorded scope.
- `Automated checks passed` — named scanners/tests actually executed.
- `Sandbox execution passed` — code was run in a disposable isolated environment.
Never use `virus-free`, `malware-free` or `fully secure` without a clearly defined and independently supported scope.
