# Resize Blend

Change the radius of existing blend faces.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import ResizeBlendFeature, Point3d, Vector3d

feature = (ResizeBlendFeature.create_by_faces(blend_faces, 3)).commit_feature()
```

Select existing blend faces and supply a positive radius in work-part units.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = ResizeBlendFeature.get_properties(feature)
schema = ResizeBlendFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.
