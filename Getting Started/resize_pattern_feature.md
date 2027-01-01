# Resize Pattern Feature

`ResizePatternFeature` changes an existing arrangement of faces. For
example, resize a row of three blind holes to four at a pitch of 6
work-part units.

```python
from nxopenkit import ResizePatternFeature, Vector3d

with ResizePatternFeature.create_by_faces(seed_faces, pattern_faces) as builder:
    feature = builder.linear(Vector3d(1, 0, 0), 4, 6).commit_feature()
```

## Select the seed and members

Select the faces of one complete seed member and the other members on the
current body. For a blind hole, include the cylindrical wall and drill tip.
The wrapper adds the seed to the Pattern Face collector and removes duplicate
tags. Use the body's faces to locate copies when the pattern feature returns
no faces. Check that the enlarged pattern fits inside the body.

## Layout

Use `second_direction(vector, count, pitch)` after `linear()` for a grid.
Use `circular(origin, axis, count, angle)` for a circular layout with a
`Point3d` origin, `Vector3d` axis and angle in degrees. To create a new
pattern from one selection, see [Pattern Face](pattern_face_feature.md).
