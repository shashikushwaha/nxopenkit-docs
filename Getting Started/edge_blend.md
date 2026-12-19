# Edge Blend Feature

`EdgeBlendFeature` rounds selected edges in the active NX work part. It supports constant-radius edge sets and variable-radius control points. Open the intended part and select edges that can accommodate the radius before running the examples.

## Create a blend

```python
from nxopenkit import EdgeBlendFeature, Part

edges = Part.get_edges("BLEND_EDGE*")
blend = EdgeBlendFeature.create_by_edges(edges, radius=3)
feature = blend.commit_feature()
```

Replace the name pattern with edge names in your model. Radius uses the active part's units. An NX expression string such as `"blend_radius"` can also be used when it exists in the part.

## Use different radii

Add another edge set before committing. Each set has its own radius.

```python
first = Part.get_edges("FIRST_SET*")
second = Part.get_edges("SECOND_SET*")

feature = (
    EdgeBlendFeature.create_by_edges(first, radius=3)
    .add_edge_set(second, radius=5)
    .commit_feature()
)
```

## Variable radius

Choose an edge and a base radius. Add control points along that edge with `add_variable_radius()` before committing.

```python
from nxopenkit import EdgeBlendFeature, Part

edge = Part.get_edges("BLEND_EDGE*")[0]
feature = (
    EdgeBlendFeature.create_by_edges([edge], radius=3)
    .add_variable_radius(edge, parameter=50, radius=5)
    .commit_feature()
)
```

The parameter is passed to NX as an edge parameter. With `is_arclength=True`, it represents an arc length in part units along the edge. Direction follows the edge's orientation. NX expression strings are accepted for the parameter and radius.

For several control points, use the convenience factory

```python
feature = EdgeBlendFeature.create_by_variable_radius(
    edge, radius=3, radius_points=[(25, 4), (75, 5)],
).commit_feature()
```

Each pair contains the parameter and radius. Select the edge in an edge set before adding control points. The example calls are alternatives.

## Settings

`settings()` accepts optional modeling tolerance, self-intersection removal and rolling over smooth edges. Omitted settings retain their current values.

```python
feature = (
    EdgeBlendFeature.create_by_edges(edges, radius=3)
    .settings(tolerance=0.01, remove_self_intersection=True, roll_over_smooth_edge=False)
    .commit_feature()
)
```

Use a positive, finite tolerance. NX determines whether the selected geometry and settings permit the blend.

## Cleanup

`commit_feature()` returns a `Feature` wrapper. Use a context manager or call `destroy()` if you abandon a builder.

```python
with EdgeBlendFeature.create_by_edges(edges, radius=3) as blend:
    feature = blend.commit_feature()
```

See [Feature Overview](feature_overview.md) for the general workflow.
