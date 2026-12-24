[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/Getting%20Started/extrude_feature.md)

# Extrude Feature

Before running these examples, open or create an NX part and make sure it is the active work part. Profile and target names such as `PROFILE*` and `TARGET*` are examples that may need to be changed for your model.

`ExtrudeFeature` creates a feature by extruding one or more profile curves along a direction.

```python
from nxopenkit import ExtrudeFeature
```

## Basic Extrusion

Use `create_extrude()` with profile curves, a start distance, and an optional end distance:

```python
from nxopenkit import ExtrudeFeature, Part

profiles = Part.get_curves("PROFILE*")

extrude = ExtrudeFeature.create_extrude(
    curves=profiles,
    start_distance=0,
    end_distance=50,
)

feature = extrude.commit_feature()
```

At least one profile curve is required.

## Direction

The default direction is positive Z:

```python
Vector3d(0, 0, 1)
```

Supply a custom direction with `direction`:

```python
from nxopenkit import ExtrudeFeature, Vector3d

extrude = ExtrudeFeature.create_extrude(
    profiles,
    0,
    50,
    direction=Vector3d(1, 0, 0),
)
```

The supplied vector is normalized by the builder.

## Start and End Limits

Distances may be numbers or strings containing valid NX expressions:

```python
extrude = ExtrudeFeature.create_extrude(
    profiles,
    start_distance=-10,
    end_distance="50",
)
```

If `end_distance` is omitted, the NX extrusion limit may remain unset until configured through `nx_builder` or an NXOpen workflow.

## Settings

Use `settings()` to configure the body style and tolerances:

```python
import NXOpen

extrude.settings(
    body_type=NXOpen.GeometricUtilities.FeatureOptions.BodyStyle.Solid,
    tolerance=0.01,
)
```

`tolerance` must be a finite positive number when supplied.

## Offset

Use `offset()` for symmetric or nonsymmetric offsets:

```python
import NXOpen

extrude.offset(
    NXOpen.GeometricUtilities.Type.SymmetricOffset,
    end_offset=5,
)
```

For a nonsymmetric offset, provide both offsets:

```python
extrude.offset(
    NXOpen.GeometricUtilities.Type.NonsymmetricOffset,
    end_offset=5,
    start_offset=2,
)
```

## Boolean Operation

Use `boolean()` to unite, subtract, or intersect the extrusion:

```python
import NXOpen

extrude.boolean(
    NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Unite,
    [target_body],
)
```

Target bodies are required except for Create operations.

## Draft

Use `draft()` to apply a simple draft angle:

```python
extrude.draft(
    draft_type=NXOpen.GeometricUtilities.SimpleDraft.SimpleDraftType.SimpleFromProfile,
    draft_angle=5,
)
```

An optional `draft_option` can be supplied for NXOpen `MultiDraft` angle configuration.

## Complete Example

```python
import NXOpen

from nxopenkit import ExtrudeFeature, Part, Vector3d

profiles = Part.get_curves("PROFILE*")
target = Part.get_bodies("TARGET*")[0]

feature = (
    ExtrudeFeature.create_extrude(
        profiles,
        start_distance=0,
        end_distance=50,
        direction=Vector3d(0, 0, 1),
    )
    .settings(
        body_type=NXOpen.GeometricUtilities.FeatureOptions.BodyStyle.Solid,
        tolerance=0.01,
    )
    .boolean(
        NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Unite,
        [target],
    )
    .commit_feature()
)
```

## Accessing the NXOpen Builder

```python
nx_builder = extrude.nx_builder
print(type(nx_builder).__name__)
```

The returned object is `NXOpen.Features.ExtrudeBuilder`.

## Next Steps

- [Revolve Feature](revolve_feature.md)
- [Boolean Feature](boolean_feature.md)
- [Feature Overview](feature_overview.md)

## Name and identify an extrusion

New features receive an automatic name and persistent `NXOPENKIT_ID`.
Choose an explicit name after committing. All output entities are named,
including bodies, faces and edges. Existing IDs are preserved.

```python
from nxopenkit import ExtrudeFeature, Part

profiles = Part.get_curves("PROFILE*")
with ExtrudeFeature.create_extrude(profiles, 0, 25) as builder:
    plate = builder.commit_feature().naming("BASE_PLATE")
```

The name is optional. `plate.naming()` generates a unique base name. Duplicate
explicit names roll back naming only, leaving feature creation intact.
See [Feature Overview](feature_overview.md#automatic-feature-naming) for shared
entity behavior and the migration from builder naming.

## Inspect and edit an existing extrusion

```python
import json
from nxopenkit import ExtrudeFeature

plate = ExtrudeFeature.find(name="BASE_PLATE")
snapshot = json.loads(ExtrudeFeature.to_json(plate))
print(snapshot["properties"]["limits"]["end_distance"])
print(ExtrudeFeature.get_schema())

patch = {"limits": {"end_distance": 50}}
ExtrudeFeature.validate_changes(plate, patch)
ExtrudeFeature.preview_changes(plate, patch)
plate = ExtrudeFeature.update_properties(plate, patch)
```

Use `find(tag=...)` for a current session or `find(unique_id=...)` for a saved
feature attribute. Missing or ambiguous matches raise an error. Reading an
older feature leaves its name and attributes unchanged. The snapshot includes
the work-part tag, feature identity, section tags, dependencies and output
bodies with their faces and edges.

You can also stage edits in a context manager. Commit before leaving the
block to retain changes. Keep unrelated NX operations outside the block
because rollback returns the part to the editor's undo mark.

```python
with ExtrudeFeature.edit(plate) as editor:
    editor.limits(end_distance=60)
    editor.apply_changes({"draft": {"type": "FROM_PROFILE", "angle": 2}})
    plate = editor.commit_feature()
```

### Editable fields

| Group | Patch fields and restrictions |
| --- | --- |
| limits | `start_distance`, `end_distance` for independent value limits |
| draft | `type` accepts NONE, FROM_PROFILE or FROM_START. Set `angle` for single-angle draft |
| offset | `type` accepts NONE, SINGLE, SYMMETRIC or NONSYMMETRIC. Use `end_offset` and, for NONSYMMETRIC only, `start_offset` |
| direction | `vector` is a nonzero list of three numbers. It replaces the direction with a fixed vector and can break an existing direction association |
| boolean | `operation` accepts CREATE, UNITE, SUBTRACT or INTERSECT. Supply work-part body `target_tags` for Boolean operations and an empty list for CREATE |
| settings | `body_type` accepts SOLID or SHEET. Positive `distance_tolerance`, `chaining_tolerance`, `planar_tolerance` and `angular_tolerance` use NX builder units |

Only send fields you want to change. Section references, limit modes,
dependencies and output metadata are read-only in JSON. Expression snapshots
include the formula, name, numerical value and unit. Numeric edits use the
expression's units. Formula strings are evaluated by NX. Replacing an
existing nonnumeric formula requires `replace_formulas=True`. Review shared
expressions and dependent features before doing this. Validation checks the
patch structure and active modes. Use preview to exercise the NX solver.

## Agent tools

Run the following inside the NX host. Select one extrusion feature in the
Part Navigator or pass `name`, `tag` or `unique_id` to `inspect_extrude`.

```python
from nxopenkit.agent import call_tool

def run(tool, **args):
    reply = call_tool(tool, **args)
    if not reply["ok"]:
        raise ValueError(reply["error"]["message"])
    return reply["result"]

snapshot = run("inspect_extrude")
schema = run("extrude_schema")
args = dict(snapshot=snapshot, changes={"limits": {"end_distance": 50}})
run("validate_extrude", **args)
run("preview_extrude", **args)
result = run("edit_extrude", **args)
# To revert while this is still the newest visible undo mark:
# run("undo_operation", undo_token=result["undo_token"])
```

Preview rolls back before returning. Edit checks the supplied snapshot against
the current work part and feature. Reinspect if it changed. The result contains
an undo token and a refreshed snapshot, or a metadata warning if the reread
failed. Register these tools in your MCP host to expose them to an agent.

## Shared feature naming and editing infrastructure

`Feature.naming()` is available on every modeling feature wrapper. For example:

```python
from nxopenkit import BlockFeature, Point

origin = Point.create_from_coordinates(0, 0, 0)
with BlockFeature.create_by_origin_lengths(origin, 10, 20, 30) as builder:
    block = builder.commit_feature().naming("BASE_BLOCK")
```

All modeling feature builders automatically assign unique feature names and
UUIDs on creation. Use `feature.naming()` after commit to customize
the feature and all output names. Generated base names use the native feature
type. Existing IDs persist when renaming.

The common FeatureBuilder also implements feature lookup, inspection, JSON
serialization, edit preview, commit and rollback for feature types that
provide native builder and property mapping implementations. ExtrudeFeature
currently provides those mappings.
