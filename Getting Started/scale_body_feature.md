# Scale Body

Scale bodies uniformly about a reference point.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import ScaleBodyFeature, Point3d, Vector3d

feature = (ScaleBodyFeature.create_uniform([body], center_point, 2)).commit_feature()
```

The center is a Point wrapper. The factor must be positive and is dimensionless.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = ScaleBodyFeature.get_properties(feature)
schema = ScaleBodyFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `uniform_scale(factor)`, `general_scale(coordinate_system, x, y, z)` or `axisymmetric_scale(direction, along, radial)` for scaling. Factors are positive and dimensionless.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
