# Through Curve Mesh

Create a surface from two intersecting families of curves.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import ThroughCurveMeshFeature, Point3d, Vector3d

feature = (ThroughCurveMeshFeature.create_by_sections(primary, cross)).commit_feature()
```

Each family needs at least two ordered sections. Curves must intersect appropriately for NX to construct the mesh.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = ThroughCurveMeshFeature.get_properties(feature)
schema = ThroughCurveMeshFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `settings(position_tolerance=0.01, tangent_tolerance=0.1, curvature_tolerance=0.1)` and `output(solid=False)`.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
