# Match Edge Feature

`MatchEdgeFeature` changes a surface boundary to match selected edges,
curves or faces. This example matches positions along two sheet edges.

```python
from nxopenkit import MatchEdgeFeature

with MatchEdgeFeature.create_by_targets(source_face, [target_edge]) as builder:
    builder.edit_edge(source_edge, source_face)
    feature = builder.matching().continuity(0).commit_feature()
```

## Choose the source edge

For Match Edge, select the source face and target edge, then call
`edit_edge(source_edge, source_face)` before committing. This loads NX's
internal edit-edge data after selection. The source edge must belong to the
selected face and remain valid in the current model.
NX rejects editing an edge whose parent face is trimmed. Select an edge on a
naturally bounded surface, such as an appropriate ruled or lofted sheet.
Bounded Plane output can have a trimmed parent face and is unsuitable for this
selection. NX determines whether the selected face is editable.

## Matching and continuity

- `matching(mode, exact=...)` selects `MatchType` and `MatchExact`. The
  default mode is `MATCH_EDGE_TO_EDGE`.
- `continuity(order)` accepts 0 through 3 for G0 through G3 and defaults
  to G1. Use `copy=True` to create a copy or `reverse=True` to flip the target.
- `constraints(start, end)` takes an `EdgeConstraint` at each end. Both
  default to `FREE`. Set `lock_start` and `lock_end` independently.
- `blending(radius)` sets the blend radius in work-part units.

The named enum options also accept their NX string values. Unknown values
raise `ValueError`.
