# Cone Feature

`ConeFeature` supports all five NX cone construction modes. Each factory returns
an active builder supporting fluent `.settings()`, `.boolean()` and
`.commit_feature()`. The committed result is a `Feature` wrapper.

## Construction modes

| Factory | Required geometry and dimensions |
| --- | --- |
| `create_by_diameters_and_height` | `origin`, `axis`; optional `base_diameter=50`, `top_diameter=0`, `height=25` |
| `create_by_diameters_and_half_angle` | `origin`, `axis`, `base_diameter`, `top_diameter`, `half_angle` |
| `create_by_base_diameter_height_and_half_angle` | `origin`, `axis`, `base_diameter`, `height`, `half_angle` |
| `create_by_top_diameter_height_and_half_angle` | `origin`, `axis`, `top_diameter`, `height`, `half_angle` |
| `create_by_two_coaxial_arcs` | `base_arc`, `top_arc` as wrapped arc curves |

`origin` is the base center as a `Point3d`. `axis` is a nonzero `Vector3d`
pointing toward the top. Lengths use the work part's units. Thus a value of 50
means 50 millimeters in a millimeter part and 50 inches in an inch part.
Half-angle is measured in degrees between the cone axis and its sloping side.
Dimension arguments accept numbers or NX expression strings such as `"width/2"`.

```python
from nxopenkit import ConeFeature, Point3d, Vector3d

origin = Point3d(0, 0, 0)
axis = Vector3d(0, 0, 1)

# NX defaults: base diameter 50, top diameter 0, height 25.
cone = ConeFeature.create_by_diameters_and_height(origin, axis).commit_feature()

# Each of these alternatives defines base 50, top 10, height 20.
cone = ConeFeature.create_by_diameters_and_half_angle(
    origin, axis, 50, 10, 45,
).commit_feature()

cone = ConeFeature.create_by_base_diameter_height_and_half_angle(
    origin, axis, 50, 20, 45,
).commit_feature()

cone = ConeFeature.create_by_top_diameter_height_and_half_angle(
    origin, axis, 10, 20, 45,
).commit_feature()

# Obtain existing arc wrappers through Part.get_curves() or another wrapper.
cone = ConeFeature.create_by_two_coaxial_arcs(base_arc, top_arc).commit_feature()
```

Arc inputs must wrap NX arc curves. Their planes must be parallel and separated,
and the center-to-center vector must be parallel to both plane normals. The
arcs determine the diameters and height. Raw NX objects and non-arc geometry
are rejected. Arc mode uses the native `TwoCoaxialArcs` mode, preserving its
geometry references rather than converting the arcs into fixed dimensions.

The original constructor remains supported.

```python
cone = ConeFeature(origin, axis, 50, 10, 20).commit_feature()
```

## Boolean operations

`boolean(boolean_option, boolean_target_body=())` accepts `BooleanType.Create`,
`Unite`, `Subtract` or `Intersect`. Supply a sequence of `Body` wrappers for
Unite, Subtract or Intersect. Create uses no targets and creates a separate body.

```python
from nxopenkit.core import BooleanType

feature = (
    ConeFeature.create_by_diameters_and_height(origin, axis, 20, 10, 20)
    .boolean(BooleanType.Subtract, [target_body])
    .settings(associate_origin=False)
    .commit_feature()
    .naming("CONICAL_CUT")
)
```

## Settings and builder access

`settings(associate_origin=False)` sets NX's `ParentAssociativity` option for the
cone axis and returns the builder. Only `bool` values are accepted. Calling the
method without arguments requests False. If the method is not called, the
native builder retains its default.

Fixed-coordinate axes have no parent reference. NX may reset the requested
associativity flag to False after commit in that case. Setting it to True does
not create a parent geometry reference. Inspection reports the value returned
by NX, including this normalization.

`nx_builder` exposes the active `NXOpen.Features.ConeBuilder` when native access
is needed. It raises `RuntimeError` after commit or cleanup. Commit uses shared
builder cleanup and rollback handling. Use a context manager when performing
separate configuration steps that may fail before commit.

## Validation

- Base diameter and height must be positive. Top diameter may be zero.
- Half-angle must be strictly greater than 0 and less than 90 degrees.
- With two diameters and a positive half-angle, base diameter must exceed top diameter.
- With base diameter, height and angle, the computed top diameter cannot be negative.
- Booleans used as numbers, non-finite numbers, empty formulas, invalid wrappers
  and zero axis vectors are rejected before native builder creation.
- NX validates relationships involving expression formulas and Boolean geometry.

Invalid types raise `TypeError`; invalid numeric or geometric inputs raise
`ValueError`. Native commit failures are rolled back through the shared builder.

## Naming and editing

All outputs receive automatic names and persistent IDs on creation.
Use `feature.naming("MY_CONE")` after commit to rename the feature and its outputs.
Existing IDs are preserved. The shared inspection API exposes the feature's
actual dimension expressions and `settings.associate_origin`.

```python
snapshot = ConeFeature.get_properties(feature)
schema = ConeFeature.get_schema(feature)
```

Changing construction mode or replacing arc references through JSON is not
supported. Use the actual fields returned by inspection for numerical edits.
See [Feature Overview](feature_overview.md) for validation, preview and rollback.
