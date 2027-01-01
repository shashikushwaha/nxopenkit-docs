# Blend Corner Feature

`BlendCornerFeature` creates a transition surface where existing blends
meet. Use `create_by_center()` for an automatic center or pass a `Point3d`
to specify one.

## Setback curves

Supply at least two setbacks in boundary order on blends of the same body.
Choose the iso-parametric direction `"U"` or `"V"` for each setback curve.
The point must lie on the intended face. At commit the wrapper adds missing
transition curves between consecutive setbacks, including the last and first.
Existing transition settings on `nx_builder` are preserved.

```python
from nxopenkit import BlendCornerFeature

with BlendCornerFeature.create_by_center() as builder:
    builder.setback_point([first_face], first_point, direction="U")
    builder.setback_point([second_face], second_point, direction="V")
    feature = builder.settings(sew=True).commit_feature()
```

The older `setback()` method does not supply a point. Recreate the builder
using `setback_point()` before committing.

Pass a wrapped `Point` to `setback_point()`. Its `direction` accepts a
`SetbackDirection` member or the corresponding NX string. An invalid name
raises `ValueError`. Use `flipped=True` to reverse the arc direction.
Check that consecutive arc ends lie on a common wall and leave room
between the setbacks and the existing junction for the bridges.

## Settings

`settings()` defaults to G1 continuity and sewing to the body. Choose
`curvature=True` for G2 and `sew=False` to leave the surface separate.
Supply `fullness` to adjust the transition shape.
