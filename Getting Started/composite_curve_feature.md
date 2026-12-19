# Composite curve feature

Create a composite curve from ordered NXOpenKit curves or edges.

```python
from nxopenkit import CompositeCurveFeature

with CompositeCurveFeature.create_by_curves([line1, line2]) as builder:
    builder.settings(is_associate=True, hide_original=False)
    feature = builder.commit_feature()
```

Use `create_by_connected_curves(curve)` or
`create_by_connected_edges(edge)` to select connected geometry. The
`create_by_tangent_curves()` and `create_by_tangent_edges()` factories
select tangent chains. `advance_curve_fit()` configures fitting before
commit. The active NX builder is available through `nx_builder`.
