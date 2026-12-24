# Split Face

Divide faces using a curve chain or datum plane.

## Create

With an active NX work part and the indicated geometry wrappers,

```python
from nxopenkit import SplitFaceFeature, Point3d, Vector3d

feature = (SplitFaceFeature.create_by_tools(faces, [curve])).commit_feature()
```

Tools may contain ICurve or DatumPlane wrappers. Curve chains are passed to NX as a section.

Numeric distances and tolerances use work-part units. Where accepted,
NX expression strings can be supplied instead of numbers. Invalid geometry
may be rejected by NX at commit. Use a context manager to release an
uncommitted builder if configuration fails.

## Inspect and edit

```python
snapshot = SplitFaceFeature.get_properties(feature)
schema = SplitFaceFeature.get_schema(feature)
```

Use the returned expression and settings keys when preparing an edit.
See [Feature Overview](feature_overview.md) for validation and preview.
The committed feature and its outputs receive NXOpenKit names and IDs.

## Additional controls

Use `settings(tolerance=0.01)` and `projection(extend=False, project_curves_on_face=False, blank_tools=False)` for tool options.

The `nx_builder` property returns the active native NX builder. It raises
`RuntimeError` after the builder is closed.
