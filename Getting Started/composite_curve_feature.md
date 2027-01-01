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
select tangent chains. Use the shared fitting options before commit.

```python
from nxopenkit import AdvancedCurveFit

builder.advanced_curve_fit(AdvancedCurveFit(
    method=AdvancedCurveFit.Method.DEGREE_AND_TOLERANCE,
    tolerance=0.001,
    degree=3,
))
```

The legacy `advance_curve_fit()` call remains available. The active NX
builder is available through `nx_builder`.


## Feature naming

A newly committed feature receives an available name such as `COMPOSITE_CURVE_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("PROFILE_CHAIN")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
