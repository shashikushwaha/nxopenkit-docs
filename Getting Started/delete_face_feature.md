# Delete Face

Remove selected faces with optional healing.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import DeleteFaceFeature, Point3d, Vector3d

feature = (DeleteFaceFeature.create_by_faces(faces, heal=True).settings(heal=True, heal_planar=False)).commit_feature()
```

Healing depends on the surrounding geometry.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = DeleteFaceFeature.get_properties(feature)
schema = DeleteFaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `blend_limits(maximum_radius, partial=False)` and `hole_limit(maximum_diameter)` to restrict recognized blends and holes.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
