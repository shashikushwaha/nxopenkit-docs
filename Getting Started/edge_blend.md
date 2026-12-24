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

## Blend the current NX selection

Select edges in the NX graphics window before invoking the script or agent tool.

```python
from nxopenkit import Selection, EdgeBlendFeature

print(Selection.describe())
with EdgeBlendFeature.create_from_selection(radius=5) as builder:
    feature = builder.commit_feature()
```

Radius is in work-part length units. For a 5 mm blend, use 5 in a millimeter
part or convert to the part's units first. The selection must contain only
edges. An empty or mixed selection raises an error.

An agent can expose `Selection.describe()` as a read-only tool and the blend
operation as a separate tool. Execute both inside the active NX UI session.
Selection tags identify objects in that session and can become stale after
model changes. Re-read selection before committing. Headless sessions have no
graphics-window selection.

For example, after interpreting “apply a 5 mm blend on selected edge”, the
agent checks the selection type and part units, then invokes the blend tool.
If a face or curve is selected, ask the user to select an edge or specify the
intended operation. A face can have multiple boundary edges.

For commands with explicit millimeter values, use the unit-aware factory

```python
with EdgeBlendFeature.create_from_selection_mm(radius=5) as builder:
    feature = builder.commit_feature()
```

This converts millimeters to inches for an inch work part and rejects
unsupported unit systems.

An agent tool can call the following operation after validating the user request

```python
def apply_selected_edge_blend(radius_mm: float):
    from nxopenkit import EdgeBlendFeature
    feature = EdgeBlendFeature.apply_to_selection_mm(radius_mm)
    return {"feature_tag": feature.tag}
```

Register this function with your agent's MCP server and execute it in the
active NX UI session. The function commits the feature. NX can reject a radius
that does not fit the selected geometry.

## Agent tool interface

Run these functions inside the active NX UI process. They return dictionaries
that can be serialized as JSON. Register `call_tool` with your MCP transport
or other agent host.

```python
from nxopenkit.agent import call_tool

inspection = call_tool("inspect_selection")
snapshot = inspection["result"]
preview = call_tool("preview_edge_blend", radius_mm=5, snapshot=snapshot)
# After the user approves the change:
result = call_tool("apply_edge_blend", radius_mm=5, snapshot=snapshot)
# To undo the most recent operation:
if result["ok"]:
    undo = call_tool("undo_operation", undo_token=result["result"]["undo_token"])
```

Check `ok` before reading `result`. Failures contain an error code and
message. Selection changes require a fresh inspection. Preview is transient
and is discarded when the call returns. Applying creates a feature using
millimeters converted to the work part's units. The result includes feature
and body tags and an undo token. Tokens work in the current process and undo
is refused if a later visible NX undo mark exists or the work part changed.
Use NX Undo to review later operations. The toolkit provides the tool
functions; the host must arrange execution on the NX UI thread and expose
its own MCP transport.


## Feature naming

A newly committed feature receives an available name such as `EDGE_BLEND_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("OUTSIDE_FILLET")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
