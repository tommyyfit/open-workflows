# Cutaway and exploded-view composition

Use an image model for visual appearance, material, lighting, and spatial composition. Keep exact technical labels, measurements, arrows, and legends in a separate deterministic layer.

## Brief the illustration

Specify:

- One identifiable subject and the intended viewing angle.
- Which internal components must be visible and which remain intact.
- Spatial relationships: nested, adjacent, layered, connected, or exploded.
- Material cues and a restrained lighting/background treatment.
- Whether the output needs a transparent background and whether the current image tool supports it.
- Explicit exclusions: invented text, logos, labels, dimensions, extra components, and unsupported mechanisms.

Keep the subject fully inside the frame with clean margins. Ask for one coherent view, not a collage of competing angles. Use a neutral isolated background for cutouts unless the user requests a scene.

## Separate image and annotation

1. Generate the illustration without text, callout numbers, logos, or measurement marks.
2. Inspect whether the visible parts correspond to the supplied reference material.
3. Add labels, leaders, numbering, dimensions, and captions in HTML/SVG or another deterministic layout tool.
4. Make each leader terminate on the correct component. Avoid crossings and ambiguous anchors.
5. Include a note distinguishing an explanatory illustration from a manufacturer drawing, medical image, or engineering specification.

If transparent output is unavailable, use a plain background and say so. Do not fake transparency with a checkerboard baked into the image. If the host cannot expose the generated asset to a document renderer, present the image and its separately rendered annotation rather than inventing a file path.

## Fidelity limits

- Do not invent internal components to fill empty space.
- Do not imply scale, material, manufacturing tolerances, or exact assembly unless a reliable reference supports it.
- For human or animal anatomy, verify the represented structure against an appropriate authoritative source and label simplifications. Do not use the illustration to diagnose or recommend treatment.
- For safety-critical machinery, vehicles, electrical systems, or products, state that the illustration is explanatory and not an instruction for construction, repair, or operation.
- Respect trademarks and supplied reference images; do not add unrequested brand marks or copy a protected design in a way that substitutes for the original.
