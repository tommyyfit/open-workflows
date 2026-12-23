# Maps and scientific illustrations

## Factual maps

A factual map must be built from real, traceable geographic inputs, not from an image model's visual memory.

Require, as applicable:

- Coordinate reference system and coordinate order.
- Verified coordinates or a cited geospatial source.
- Geographic extent, date/time, projection, and scale.
- Boundary and route definitions, including whether lines are approximate.
- Legend, units, classification method, and missing-data treatment.
- Source and licensing/attribution requirements for basemaps or geographic datasets.

Use a deterministic GIS, plotting, or SVG workflow supported by the host. Do not invent coordinates, borders, coastlines, routes, labels, or distances. Do not infer a route from a place-name sequence if the path matters. For time-sensitive hazards or live conditions, verify freshness and timestamp the map.

If the supplied information only supports a schematic, label it “schematic” and remove geographic precision cues. Do not present an AI-generated map as navigational, legal-boundary, emergency, or survey-grade information.

## Conceptual science visuals

Image generation can help communicate a concept when exact spatial measurements are not the point. Good candidates include a simplified carbon cycle, a planetary-science concept, a stylized cell, or an explanatory view of a physical process.

For each visual:

1. Define the scientific claim and the audience's expected level.
2. Verify the key entities and relationships against supplied or authoritative sources.
3. Mark the image as conceptual or not to scale when it is not a literal measurement.
4. Put exact terms, arrows, units, legends, and citations in a separate layer.
5. Check directionality and relationships: arrows must mean what the caption says they mean.
6. Avoid implying certainty where the science is unsettled; distinguish established mechanism, model, and hypothesis.

## High-stakes subject matter

An illustration of anatomy, disease, medication, climate hazards, engineering, or public infrastructure can be educational but may be mistaken for operational guidance. Use authoritative references, state scope and simplifications, and avoid diagnosis, treatment, emergency navigation, or safety instructions. Where exactness matters, prefer an existing validated diagram or data product over generated art.
