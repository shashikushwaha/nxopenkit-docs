# Offset Face

Offset solid faces along their normals.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import OffsetFaceFeature, Point3d, Vector3d

feature = (OffsetFaceFeature.create_by_faces(faces, 2, reverse=False)).commit_feature()
```

faces must be a nonempty list of Face wrappers. The distance is positive in work-part length units.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = OffsetFaceFeature.get_properties(feature)
schema = OffsetFaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `settings(reverse=True)` to reverse the offset direction.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
