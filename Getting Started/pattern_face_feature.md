# Pattern Face Feature

`PatternFaceFeature` repeats selected faces on a body. For a hole, select
all the faces that define one hole. This example places two members at
a pitch of 7 work-part units along X.

```python
from nxopenkit import PatternFaceFeature, Vector3d

with PatternFaceFeature.create_by_faces(hole_faces) as builder:
    feature = builder.linear(Vector3d(1, 0, 0), 2, 7).commit_feature()
```

## Layout and copying

- Add a row with `second_direction(vector, count, pitch)` after `linear()`.
- For a circular pattern use `circular(origin, axis, count, angle)` with a
  `Point3d`, a `Vector3d` and angular spacing in degrees.
- `recognize(pattern=True, coaxial=False, coplanar=False)` controls which
  related faces NX recognizes.
- `copying(threads=True, chamfer_labels=True)` copies the corresponding
  details. Both options default to `False`.

Use [Resize Pattern](resize_pattern_feature.md) to change an existing layout
or [Pattern Geometry](pattern_geometry_feature.md) to repeat whole bodies.
