# Move Face

Translate faces and adapt the surrounding solid.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import MoveFaceFeature, Point3d, Vector3d

feature = (MoveFaceFeature.create_by_direction(faces, Point3d(0, 0, 0), Vector3d(0, 0, 1), 2).settings(paste=True, heal=True)).commit_feature()
```

The direction is normalized. Distance may be signed. Paste and heal control the native move operation.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = MoveFaceFeature.get_properties(feature)
schema = MoveFaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `settings(paste=True, heal=True)` to control pasting and healing.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
