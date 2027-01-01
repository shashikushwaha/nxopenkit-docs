# Pattern Geometry Feature

`PatternGeometryFeature` repeats displayable objects such as curves and
bodies. This linear pattern has three members at a pitch of 20 work-part
units along X.

```python
from nxopenkit import PatternGeometryFeature, Vector3d

with PatternGeometryFeature.create_by_geometry([body]) as builder:
    feature = builder.linear(Vector3d(1, 0, 0), 3, 20).settings().commit_feature()
```

## Layout and orientation

Follow `linear()` with `second_direction(vector, count, pitch)` for a grid.
For a circular layout, use `circular(origin, axis, count, angle)` with a
`Point3d`, a `Vector3d` and spacing in degrees.

`orientation(mode)` accepts a `PatternGeometryFeature.Orientation` member
such as `FIXED` or `FOLLOW_PATTERN`, or its NX string value. An unknown
name raises `ValueError`. `settings()` defaults to an associative pattern
with the original visible and thread copying disabled.

## Inspect and edit a committed pattern

```python
from nxopenkit import PatternGeometryFeature

properties = PatternGeometryFeature.get_properties(feature)
updated = PatternGeometryFeature.update_properties(
    feature, {"settings": {"hide_original": True}}
)
```

See the [feature overview](feature_overview.md) for validation, preview
and editing. To copy selected faces, use [Pattern Face](pattern_face_feature.md).
