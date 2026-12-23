# Free local motion-graphics toolchain

All tools below are free to use and open-source. This list is a practical starting point, not a promise that every tool is installed on the user's machine. Verify current project licensing and platform support before commercial distribution.

## Core stack

| Tool | Role | Use it for |
|---|---|---|
| Blender | 3D, animation, lighting, compositing | Product reveals, 3D typography, dimensional logo scenes, procedural environments |
| FFmpeg | Media pipeline | Render assembly, transitions, audio mix, encoding, metadata and frame extraction |
| HTML / CSS / SVG / JavaScript | Vector motion design | Kinetic typography, animated UI, shape systems, charts, transitions and lower thirds |
| Kdenlive | Video editing | Timeline, sequencing, audio and final review |
| Natron | Node compositor | Layer compositing, keying, masks and visual effects |
| Inkscape | Vector authoring | Logos, icons, shapes, title assets |
| GIMP / Krita | Raster and paint | Texture, cleanup, matte painting and image preparation |
| Audacity | Audio editing | Cleanup, fades, sound effects and mix checks |

## Suggested production combinations

- **Fast typography-led Reel:** SVG/CSS animation + FFmpeg.
- **Premium 2D/3D hybrid ad:** Blender Eevee + SVG overlays + FFmpeg.
- **Footage-led commercial:** Kdenlive + FFmpeg + original or properly licensed audio.
- **Complex compositing:** Blender compositor or Natron, then FFmpeg.

## Hardware-aware rendering

If the workstation has an NVIDIA GPU, check that Blender detects it before selecting GPU rendering. Prefer Eevee for rapid motion-design iteration. Use Cycles only for shots that need physically based light or reflections. Render a short preview first and monitor VRAM; do not assume every scene fits in GPU memory. A 12 GB RTX 3060 can be useful for moderate Blender scenes, but scene complexity, textures, samples and resolution determine actual performance.

## Zero-cost asset policy

Prefer:
1. user's own footage, screenshots, logos and recordings;
2. assets created directly in SVG, Blender or a paint application;
3. public-domain or CC0 assets with source and licence recorded.

Do not use a website's download button as proof of a commercial-use licence. Record source URL, author, licence, retrieval date and any attribution requirement. Do not use paid stock or free trials.

## Local AI is optional, not required

A locally run open-weight image model may be used only when:
- it runs entirely on the user's own hardware;
- the model and all add-on assets have a licence compatible with the intended use;
- no hosted inference endpoint or paid credits are used;
- the user has approved the model download and disk/GPU requirements.

The default workflow must work without any generative model. Build original visuals with vector shapes, typography, Blender and the user's real assets.
