# Extend Sheet

Extend a sheet boundary by a distance.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import ExtendSheetFeature, Point3d, Vector3d

feature = (ExtendSheetFeature.create_by_edges(boundary_edges, 5, reverse=False)).commit_feature()
```

Select boundary edges of a sheet. This uses the NX Trim/Extend operation.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = ExtendSheetFeature.get_properties(feature)
schema = ExtendSheetFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `settings(method=ExtendSheetFeature.ExtensionMethod.NATURAL_TANGENT, reverse=False, extend_new_face=False, tolerance=0.01)` to configure the extension. Other methods are NATURAL_CURVATURE and MIRRORED.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
