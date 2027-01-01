# Contour Rib Feature

`ContourRibFeature` creates a rib from support faces, profile curves and
a width. This example sets the width to 3 and height to 5 in work-part
units. Both dimensions also accept NX expression strings.

```python
from nxopenkit import ContourRibFeature

with ContourRibFeature.create_by_profile([top_face], [profile_curve], 3) as builder:
    feature = builder.height(5).commit_feature()

rib_bodies = feature.get_bodies()
```

## Height limits

Use `height(value, symmetric=True)` for a symmetric height or
`reverse=True` to reverse the direction. To terminate the rib against
selected faces, use `to_faces(limit_faces)` in place of `height()`.

NX can create a separate rib body. Inspect `feature.get_bodies()` before
assuming the support body's volume changed. For a straight rectangular
rib 16 units long with the dimensions above, the expected volume is
240 cubic work-part units.
