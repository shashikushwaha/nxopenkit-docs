# Bounded Plane

Create a planar sheet from a closed boundary.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import BoundedPlaneFeature, Point3d, Vector3d

feature = (BoundedPlaneFeature.create_by_curves(boundary)).commit_feature()
```

The boundary must form a closed planar chain.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = BoundedPlaneFeature.get_properties(feature)
schema = BoundedPlaneFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.
