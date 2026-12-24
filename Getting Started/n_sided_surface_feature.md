# N-sided Surface

Fill a closed boundary with a surface.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import NSidedSurfaceFeature, Point3d, Vector3d

feature = (NSidedSurfaceFeature.create_by_boundary(boundary).settings(trim_to_boundary=True, merge_faces=False)).commit_feature()
```

The boundary must be a closed curve chain. NX determines the surface from the selected boundary.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = NSidedSurfaceFeature.get_properties(feature)
schema = NSidedSurfaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.
