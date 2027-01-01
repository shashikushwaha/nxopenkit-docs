[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/Getting%20Started/feature_overview.md)

# Feature Overview

NXOpenKit provides feature-specific classes for creating and configuring NX modeling features. Each feature class wraps the corresponding NXOpen builder and exposes the native object when needed.

Feature creation follows this workflow:

1. Create a feature with a `create_*` class method or constructor.
2. Configure optional groups, such as settings, limits, Boolean operations, or offsets.
3. Optionally access the active NXOpen builder through `nx_builder`.
4. Commit the feature with `commit_feature()`.

## Feature Workflow

The examples assume an active NX work part, applicable Siemens entitlements
and input geometry selected in that part. Lengths use work-part units and
angles use degrees. Modeling and fitting tolerances default to 0.001.
Use `tolerances()` where available to override them. The shared chaining
tolerance is 95% of the distance tolerance.

Configuration methods return the feature object, supporting both direct and chained calls:

```python
feature = SomeFeature.create_something(...)
feature.settings()
committed_feature = feature.commit_feature()
```

The feature classes use `commit_feature()` rather than a uniform `commit()` API. It returns an NXOpenKit `Feature` wrapper.

## Revolve Example

```python
from nxopenkit import Part, Point, RevolveFeature

curves = Part.get_curves("PROFILE*")
axis = Part.get_datum_axes("REVOLVE_AXIS")[0]
axis_point = Point.create_from_coordinates(0, 0, 0)

revolve = RevolveFeature.create_revolve(
    curves,
    axis,
    axis_point,
    start_angle=0,
    end_angle=360,
)

feature = revolve.commit_feature()
```

---

## Feature Classes

Each feature class represents a specific NX feature type:

- [`BlockFeature`](block_feature.md)
- [`CylinderFeature`](cylinder_feature.md)
- [`HoleFeature`](hole.md)
- [`TrimBodyFeature`](trim_body.md)
- [`EdgeBlendFeature`](edge_blend.md)
- [`FaceBlendFeature`](face_blend.md)
- [`SphereFeature`](sphere_feature.md)
- [`ExtrudeFeature`](extrude_feature.md)
- [`RevolveFeature`](revolve_feature.md)
- [`BooleanFeature`](boolean_feature.md)
- [`DatumPlaneFeature`](datum_features.md)
- [`DatumAxisFeature`](datum_features.md)
- [`DatumCsysFeature`](datum_features.md)
- [`PointFeature`](point_feature.md)
- [`BlendCornerFeature`](blend_corner_feature.md)
- [`CoaxialFeature`](coaxial_feature.md)
- [`ContourRibFeature`](contour_rib_feature.md)
- [`CoplanarFeature`](coplanar_feature.md)
- [`DivideCurveFeature`](divide_curve_feature.md)
- [`MatchEdgeFeature`](match_edge_feature.md)
- [`MoveObjectFeature`](move_object_feature.md)
- [`OffsetCurveInFaceFeature`](offset_curve_in_face_feature.md)
- [`PatternFaceFeature`](pattern_face_feature.md)
- [`PatternGeometryFeature`](pattern_geometry_feature.md)
- [`ResizePatternFeature`](resize_pattern_feature.md)
- [`SectionSurfaceFeature`](section_surface_feature.md)
- [`SketchOnPathFeature`](sketch_on_path_feature.md)
- [`StyledBlendFeature`](styled_blend_feature.md)
- [`VariableOffsetSurfaceFeature`](variable_offset_surface_feature.md)

Use the documented `create_*` class method when available. Constructor parameters and configuration methods vary by feature class.

## Revolve Configuration

The `RevolveFeature` accepts profile curves, a direction or datum axis, an axis point, and optional start and end angles.

```python
revolve = RevolveFeature.create_revolve(
    curves,
    axis,
    axis_point,
    start_angle=0,
    end_angle=360,
)
```

### Settings

Use `settings()` to configure the body style and modeling tolerance:

```python
import NXOpen

revolve.settings(
    body_type=NXOpen.GeometricUtilities.FeatureOptions.BodyStyle.Solid,
    tolerance=0.01,
)
```

### Boolean Operation

Use `boolean()` with an NX Boolean type and a sequence of target bodies:

```python
import NXOpen

revolve.boolean(
    NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Unite,
    [target_body],
)
```

Target bodies are required for Unite, Subtract, and Intersect. Use an empty target-body sequence for Create.

### Offset

Use `offset()` for symmetric or nonsymmetric offsets:

```python
import NXOpen

revolve.offset(
    NXOpen.GeometricUtilities.Type.SymmetricOffset,
    end_offset=5.0,
)
```

For a nonsymmetric offset, provide `start_offset` as well:

```python
import NXOpen

revolve.offset(
    NXOpen.GeometricUtilities.Type.NonsymmetricOffset,
    end_offset=5.0,
    start_offset=2.0,
)
```

## Fluent Configuration

Because configuration methods return the feature object, calls can be chained:

```python
import NXOpen

feature = (
    RevolveFeature.create_revolve(
        curves,
        axis,
        axis_point,
        start_angle=0,
        end_angle=360,
    )
    .settings(body_type=NXOpen.GeometricUtilities.FeatureOptions.BodyStyle.Solid)
    .boolean(
        NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Unite,
        [target_body],
    )
    .commit_feature()
)
```

## Accessing the NXOpen Builder

Use `nx_builder` while configuring a feature. After commit, cancellation or
rollback, accessing it raises `RuntimeError`. Discard any native reference when
the builder closes. Use the committed feature's `to_nx` for subsequent queries.

```python
revolve = RevolveFeature.create_revolve(
    curves,
    axis,
    axis_point,
)

nx_builder = revolve.nx_builder

print(type(nx_builder).__name__)
```

The returned object is an `NXOpen.Features.RevolveBuilder`.

Use `nx_builder` when an NXOpen option is not yet exposed by NXOpenKit:

```python
import NXOpen

nx_builder = revolve.nx_builder
nx_builder.FeatureOptions.BodyType = (
    NXOpen.GeometricUtilities.FeatureOptions.BodyStyle.Solid
)

feature = revolve.commit_feature()
```

## NXOpenKit and NXOpen

NXOpenKit does not replace NXOpen. It provides wrappers for common workflows while preserving direct access through properties such as `nx_builder` and `to_nx`.

```python
face = Part.get_faces()[0]
nx_face = face.to_nx

print(nx_face.JournalIdentifier)
```

## Wrapper Coverage

The wrapper methods are organized to correspond to common NX dialog groups:

| NX dialog area | RevolveFeature API |
|---|---|
| Section | `curves` constructor argument |
| Axis | `direction` and `axis_point` constructor arguments |
| Limits | `start_angle` and `end_angle` constructor arguments |
| Settings | `settings()` |
| Boolean | `boolean()` |
| Offset | `offset()` |

Use the NXOpen builder for options that are not yet represented by a wrapper method.

## Next Steps

Continue with the geometry and feature documentation:

- [Creating Geometry](creating_geometry.md)
- [Block Feature](block_feature.md)
- [Cylinder Feature](cylinder_feature.md)
- [Sphere Feature](sphere_feature.md)
- [Extrude Feature](extrude_feature.md)
- [Revolve Feature](revolve_feature.md)
- [Boolean Feature](boolean_feature.md)
- [Datum Features](datum_features.md)
- [Point Feature](point_feature.md)

## Fluent feature creation

For associative modeling features, chain the factory and configuration
methods directly to `commit_feature()`.
The result is a `Feature` wrapper, so naming can follow in the same chain.

```python
feature = ShellFeature(body, 1, removed_faces=[top]).commit_feature().naming("SHELL")
feature = BlockFeature.create_by_origin_lengths(origin, 10, 20, 30).commit_feature()
```

Commit releases the native builder and uses shared rollback handling on failure.
Use a `with` block when separate configuration steps need scoped cleanup.
Access `nx_builder` only while the builder is active. Access after closure
raises `RuntimeError`. [Sketch on Path](sketch_on_path_feature.md) returns a
`Sketch` through `commit_sketch()`. [Divide Curve](divide_curve_feature.md)
returns native output objects through `commit_curves()`. File exporters
use their export commit operation rather than returning a modeling feature.

In tests, `inspect_feature(feature, verify_identity=True)` checks an already
committed feature. It is a test helper, not a public builder method.

## Automatic feature naming

All modeling feature builders assign a unique name and an `NXOPENKIT_ID`
UUID when committing a new feature. Examples are `BLOCK_001`, `HOLE_001`,
`EDGE_BLEND_001` and `DATUM_PLANE_001`. Sketch creation names the associated
modeling feature. STEP export produces a file and uses its output filename.

Call `Feature.naming(name=None)` after committing. It also works on manually
created features obtained through `Part.get_features()`.

```python
feature = builder.commit_feature().naming("BRACKET")
# Or name an existing feature
feature = Part.get_features("EXISTING_FEATURE")[0]
feature.naming("BRACKET_EXISTING")
# Generate a unique base name from the native feature type
feature.naming()
```

Naming includes all output entities. A body output receives `BRACKET_BODY_001`,
its faces `BRACKET_FACE_001`, and edges `BRACKET_EDGE_001`. Multiple bodies and
entities receive successive numbers. Direct curve, point, datum and other
outputs are included, as is geometry belonging to an output sketch. Input
profiles are not traversed unless NX reports them as outputs.

Existing output names are replaced. Existing `NXOPENKIT_ID` values are preserved
and missing IDs are generated. Shared topology can be renamed by a later
feature's naming operation. Names do not guarantee permanent face numbering
after geometric edits. Entities are deduplicated by tag.

The optional name must be a nonempty string. Names are compared without regard
to case. Explicit duplicate feature names fail. Generated names skip occupied
names. Naming requires a feature in the active work part. The method returns
`self` for chaining. Failure rolls back the naming changes only, leaving the
previously committed feature intact.

For this unreleased API, builder `naming()`, `prefix`, `name_outputs`, and the
extrusion constructor's naming arguments have been removed. Use the committed
feature's method instead. New-feature commits still invoke default naming.

```python
print(feature.to_nx.GetStringUserAttribute("NXOPENKIT_ID", -1))
```

## Inspect and edit existing features

A feature snapshot includes expressions, dependencies, outputs and supported
scalar settings. Changes to geometry selections or creation modes may
require the feature-specific controls or the native builder.

The modeling feature classes expose `find()`, `get_properties()`,
`to_json()`, `get_schema(feature)`, `validate_changes()`,
`preview_changes()` and `update_properties()` for supported feature types.
`ExtrudeFeature.get_schema()` and `ExtrudeFeature.get_schema(feature)` return
the same schema for extrude-specific property groups. `ReplaceFeature` performs
an operation on existing features and has no independent inspector or editor.
Other feature types, including shell, draft, mirror, split, thicken, cone, rib, swept, tube, thread, offset surface, sew, extract geometry and through curves, expose their native feature-owned numerical expressions
and supported builder settings through a common JSON representation.

```python
from nxopenkit import BlockFeature

feature = BlockFeature.find(name="BLOCK_001")
snapshot = BlockFeature.get_properties(feature)
schema = BlockFeature.get_schema(feature)
print(snapshot["properties"]["expressions"])
```

Each expression contains its NX name (dictionary key), description, formula,
evaluated value, unit, editability and feature usage. Use the actual
expression name obtained from inspection. For example, if the inspected
length expression is named `p17`:

```python
changes = {"expressions": {"p17": 50}}
BlockFeature.validate_changes(feature, changes)
BlockFeature.preview_changes(feature, changes)
feature = BlockFeature.update_properties(feature, changes)
```

Numbers use the expression's units. NX formula strings are accepted.
Replacing a nonnumeric formula or modifying an expression shared by several
features requires `replace_formulas=True`. Review the downstream effect
before enabling it. Read-only inputs cannot be patched.

The `settings` group contains the builder's supported scalar and Boolean
options. Its returned keys are the available inputs for that feature.
For example, a chamfer patch may contain `{"settings": {"tolerance": 0.01}}`.
Point features additionally expose a three-coordinate `settings.position`
input. Editing it replaces the point feature's position reference with a
fixed point. Sketch driving dimension expressions are included when NX
exposes them. Reference replacement, other selectors, topology, feature modes,
new sketch geometry and new constraints require dedicated operations. Some features have no editable
numerical expression or supported setting. STEP export is a file operation
and has no existing modeling feature to edit.

The shared editor stages the patch and commits it in place under one undo
mark. Preview temporarily applies and rolls back the patch. NX may reject
an otherwise valid JSON patch because of geometric constraints.

For multiple changes in one undo step, open an editor and commit once.
The generic editor copies staged values, including point coordinates.
Changing the original list later leaves the staged position unchanged.

```python
with BlockFeature.edit(feature) as editor:
    editor.apply_changes({"settings": {"associate_origin": True}})
    editor.apply_changes({"expressions": {"p17": 55}})
    updated = editor.commit_feature()
```

Use the actual editable expression name from the snapshot in place of
`p17`. Leaving the scope without committing discards the edit.

### Agent tools

Use `inspect_feature`, `feature_schema`, `validate_feature`,
`preview_feature`, `edit_feature` and `undo_operation` through
`nxopenkit.agent.call_tool`. The tools resolve the feature by name, UUID,
tag or a single selected modeling feature. The full snapshot is required
for validation, preview and edit.

```python
from nxopenkit.agent import call_tool

inspection = call_tool("inspect_feature", name="BLOCK_001")
snapshot = inspection["result"]
schema = call_tool("feature_schema", name="BLOCK_001")
changes = {"expressions": {"p17": 50}}  # Use the inspected expression name.
preview = call_tool("preview_feature", snapshot=snapshot, changes=changes)
if preview["ok"]:
    result = call_tool("edit_feature", snapshot=snapshot, changes=changes)
    if result["ok"]:
        undo_token = result["result"]["undo_token"]
```

Run the tools inside the active NX session. Register them with your MCP
host for agent access. A stale work part or feature snapshot must be
inspected again before an edit.
