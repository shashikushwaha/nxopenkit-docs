# Section Surface Feature

`SectionSurfaceFeature` builds a surface from sections along a spine.
Choose a factory according to the boundaries your section type needs.

## Linear Tangent-Tangent

Select two distinct faces with a common tangent in each section plane. For
example, use the curved walls of two parallel cylinders and a straight spine
parallel to their axes. The spine sets the direction in which the section
planes advance.

```python
from nxopenkit import SectionSurfaceFeature

with SectionSurfaceFeature.create_by_tangent_faces(start_face, end_face, [spine]) as builder:
    feature = builder.tolerances().commit_feature()
```

`tolerances()` defaults to 0.001 for distance, tangent and curvature.
Use values appropriate to the work part and the selected geometry.
The factory sets both face collectors and the curve spine. Edge guides alone
leave the tangency faces unspecified. If you use the existing fluent API,
supply both faces with `boundary_faces(start=[start_face], end=[end_face])`
and set the spine. Incomplete Linear Tangent selections raise `ValueError`
before NX attempts to commit.

## Guide-based sections

For guide-based modes use `create_by_guides()`. Linear Point Angle uses
a start guide, an end tangency face and a slope. Set the constant angle
with `angle(degrees)`.

Use `create_by_guides(start, end, section_type=..., spine=...)` to set
the section type and spine at creation. `guide(curves, position=1)`
sets an interior guide at position 1, 2 or 3. Use `section_type()` with
`SectionType` and `connectivity()` with `Continuity` for the start and
end conditions. Both accept enum members or their NX string values.
Unknown names raise `ValueError`.

## Native builder

The wrapper uses NX's extended Section Surface builder. Existing section names
are translated to its section family and subtype. The active native builder is
now a `SectionSurfaceBuilderEx`, so direct `nx_builder` property access must use
the extended API.
