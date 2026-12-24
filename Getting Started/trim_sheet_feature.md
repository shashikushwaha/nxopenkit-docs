# Trim Sheet

Trim a sheet using boundary curves and a region point.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import TrimSheetFeature, Point3d, Vector3d

feature = (TrimSheetFeature.create_by_curves([sheet], boundaries, Point3d(1205, 1210, 1200), keep=True)).commit_feature()
```

Provide a point in the region to keep or discard. Boundary curves must form valid trimming tools on the sheet.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = TrimSheetFeature.get_properties(feature)
schema = TrimSheetFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `settings(apply_to_copy=False, imprint_both_sides=False, tolerance=0.01)`, `project_normal()` or `project_along(direction)` for projection.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
