# Studio Surface

Create a surface through ordered sections and optional guides.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import StudioSurfaceFeature, Point3d, Vector3d

feature = (StudioSurfaceFeature.create_by_sections([first, second], guides=[]).settings(split_along_boundary=False)).commit_feature()
```

Sections and guides are lists of curve chains. Position, tangent and curvature tolerances can be set in settings.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = StudioSurfaceFeature.get_properties(feature)
schema = StudioSurfaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.
