# Variable Offset Surface Feature

`VariableOffsetSurfaceFeature` creates a surface whose offset varies
between locations on a source face. Supply two to four pairs. Each pair
contains a `Point3d` on the face and a signed distance in work-part units
or an NX expression.

```python
from nxopenkit import VariableOffsetSurfaceFeature

offsets = [(point_a, 1), (point_b, 3)]
with VariableOffsetSurfaceFeature.create_by_offsets(face, offsets) as builder:
    feature = builder.interpolation().commit_feature()
```

## Corners and interpolation

For four corners use `create_by_corners(face, a, b, c, d)`. Pass a
`(Point3d, distance)` pair for each corner in A, B, C, D order.

`interpolation()` uses linear interpolation. Set `cubic=True` for cubic
interpolation, `reverse=True` to reverse the offset direction or
`keep_parameterization=True` to preserve the parameterization.
Use `tolerance(value)` to override the default distance tolerance of 0.001.
