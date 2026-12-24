# Ruled Surface

Create a ruled sheet between two sections.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import RuledSurfaceFeature, Point3d, Vector3d

feature = (RuledSurfaceFeature.create_by_sections(first, second).settings(preserve_shape=False, tolerance=0.01)).commit_feature()
```

Each section is a nonempty connected curve chain.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = RuledSurfaceFeature.get_properties(feature)
schema = RuledSurfaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.
