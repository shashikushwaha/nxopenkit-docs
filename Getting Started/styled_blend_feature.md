# Styled Blend Feature

`StyledBlendFeature` blends two chains of wall faces. In this example,
`top` and `side` are adjacent faces and `spine_line` follows their shared edge.

## Walls and spine

`create_by_walls()` selects both face chains, updates the walls in NX and
initializes the radius and shape law spines. For perpendicular planar
walls, the example uses a straight spine along their entire shared edge.
This supplies the section direction explicitly if NX cannot infer a spine.

```python
from nxopenkit import StyledBlendFeature

with StyledBlendFeature.create_by_walls(top, side) as builder:
    blend = (
        builder.spine(spine_line)
        .radius_laws(2, 2)
        .shape(value=0.5)
        .connectivity()
        .trimming(StyledBlendFeature.TrimMode.TRIM_AND_ATTACH)
        .commit_feature()
    )
```

## Radius and shape laws

`radius_laws(first, second)` takes positive radii in part units or NX
expression strings. Matching formula text selects Single Tube. Different
formulas select two independent tube radii.

Depth and skew are separate laws. The wrapper passes values through on
the NX 0–100 scale, so `0.5` stays `0.5`. When you select Depth or Skew,
the wrapper sets any empty multi-transition shape law to a constant
`50` unless you supply its value. It preserves existing formulas and
transitions with nodes. To specify both values, use
`builder.shape("Skew", value=45).shape("Depth", value=55)`.
The last call selects the active shape control.

## Connectivity and trimming

Calling `spine(curves)` selects a separate spine and turns off Use Center
Curve as Spine.

Use `center_curve(curves)` to specify the center curve.

`connectivity(first, second)` sets the continuity on the two walls. Both
default to `Continuity.TANGENT`. Use `blend_options()` to reverse a wall,
extend or segment the blend, or link handles. `trimming()` defaults to
`TrimMode.TRIM_AND_ATTACH`. Other choices are `NO_TRIM`,
`TRIM_INPUT_BLENDS` and `TRIM_INPUT_WALLS`.
