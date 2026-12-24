# Replace Face

Replace faces with a selected surface.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import ReplaceFaceFeature, Point3d, Vector3d

feature = (ReplaceFaceFeature.create_by_faces(faces, replacement_face, reverse=True)).commit_feature()
```

The replacement surface must intersect the neighboring faces so NX can adapt their edges. Reverse its direction when required.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = ReplaceFaceFeature.get_properties(feature)
schema = ReplaceFaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `settings(reverse=True)` for the replacement direction and `offset(2, reverse=False)` for the replacement surface offset.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
