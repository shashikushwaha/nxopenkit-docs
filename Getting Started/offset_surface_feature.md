# Offset Surface Feature

Offsets a face set by a constant distance. Use reverse_direction to reverse the offset.

## Creation

```python
from nxopenkit import OffsetSurfaceFeature

feature = (
    OffsetSurfaceFeature.create_by_faces([face], 2, reverse_direction=False)
    .feature(output=OffsetSurfaceFeature.OutputOption.CONNECTED)
    .partial_result(True, maximum_excluded_objects=5,
                    remove_problem_vertices=True, radius=0.5)
    .settings(approximate=True, allow_step_boundaries=False, tolerance=0.01)
    .commit_feature()
)
```

The constructor also remains available. Distances, tolerance and vertex
excision radius use work-part units. Distance and radius accept NX formulas.

## Feature output

`feature(output=...)` selects CONNECTED (one feature per connected set),
EACH_FACE (one per face), or ALL (one for all faces). NX can create multiple
features for disconnected input. The commit method returns the primary feature.

## Partial result

`partial_result(enabled=False, maximum_excluded_objects=10,
remove_problem_vertices=False, radius=1)` controls whether NX attempts a
partial offset. The positive integer limit stops the operation when reached.
The radius controls excision of problematic vertices.

## Settings

`settings(approximate=False, allow_step_boundaries=False, tolerance=0.01,
interior_position=None)` sets approximation, step boundaries and tolerance.
Supply a Point3d interior position to offset away from that point. Without it,
NX uses existing surface normals. Boolean settings require bool values.
NX validates geometric feasibility during commit.

## Naming and editing

The feature receives a unique name and persistent `NXOPENKIT_ID` UUID.
Call `feature.naming("MY_FEATURE")` after committing to name the feature and
all its output entities. Omit the argument for an automatic name. The shared inspection API exposes editable feature expressions and
supported builder settings.

```python
snapshot = OffsetSurfaceFeature.get_properties(feature)
schema = OffsetSurfaceFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.
