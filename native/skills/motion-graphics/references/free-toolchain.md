# Browser-only motion graphics stack

No desktop software installation is required for the standard workflow.

| Technology | Role |
|---|---|
| Three.js | 3D scenes, camera, lighting, materials, animation, GLTF/GLB |
| WebGL 2 | Mature, broadly supported browser rendering |
| WebGPU + Three.js WebGPURenderer | Modern GPU backend and TSL node materials when supported |
| HTML / CSS / SVG | Typography, layouts, vectors, overlays, UI and captions |
| Canvas 2D | Procedural graphics, compositing and textures |
| Web Audio API | Audio timing, playback, synthesis and effects |
| MediaRecorder + canvas.captureStream() | Browser-native real-time video recording |
| WebCodecs | Optional advanced encoding path where supported |

## Renderer strategy
Start with Three.js WebGLRenderer for compatibility. Feature-detect WebGPU and use WebGPURenderer only where its capabilities justify it. Keep a working WebGL fallback: WebGPURenderer is evolving and some features differ between backends. Do not assume WebGPU availability from the browser name alone.

## Export strategy
Record the canvas stream with MediaRecorder and combine an audio stream when present. Detect supported formats at runtime using MediaRecorder.isTypeSupported(). Browser recording is generally real-time and codec support varies; do not promise MP4 unless the browser actually supports the selected MP4 MIME type. WebCodecs can provide a more advanced frame/encode pipeline, but it is not universally available and requires explicit fallback behavior.

## Performance
- Use instancing for repeated objects and limit draw calls.
- Keep geometry, texture sizes, shadows and post-processing appropriate to the target GPU.
- Offer draft/standard/high preview quality.
- Render at the requested output dimensions only when recording; avoid unnecessarily rendering the UI at 4K.
- Test the scene at mobile viewport sizes as well as desktop.

## Assets and licensing
Use user-supplied assets, original browser-generated graphics, or verified public-domain/CC0 assets. Record author, source, licence and attribution requirements. Never treat an accessible URL as proof of commercial-use rights.

## Network and privacy
A browser-only project can load Three.js from a pinned CDN, which requires internet access. This does not require installing an application or paying for a subscription, but it is not offline. Keep user media in local browser memory and do not send it to external services.
