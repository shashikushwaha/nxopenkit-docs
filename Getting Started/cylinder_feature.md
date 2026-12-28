[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/Getting%20Started/cylinder_feature.md)

# Cylinder Feature

Before running these examples, open or create an NX part and make sure it is the active work part. Name patterns such as `CYLINDER_ARC*` and `TARGET*` are illustrative. Replace them with names that exist in your NX part.

`CylinderFeature` creates cylindrical solid features in the active NX work part. It supports two construction methods:

- Axis, origin, diameter, and height
- Existing arc and height

```python
from nxopenkit import CylinderFeature
```

## Create by Axis, Diameter, and Height

Use `create_by_axis_diameter_height()` when the cylinder axis is supplied by a point and a direction-like object.

```python
from nxopenkit import CylinderFeature, Point, Vector3d

origin = Point.create_from_coordinates(0, 0, 0)
axis = Vector3d(0, 0, 1)

cylinder = CylinderFeature.create_by_axis_diameter_height(
    origin_point=origin,
    vector=axis,
    diameter=50,
    height=100,
)

feature = cylinder.commit_feature()
```

The vector does not need to be unit length. NX uses its direction. Valid axis objects include `Vector3d`, `Direction`, and `DatumAxis`.

## Create from an Arc

Use `create_by_arc_height()` to construct a cylinder from an existing arc or circular curve:

```python
from nxopenkit import CylinderFeature, Part

arc = Part.get_curves("CYLINDER_ARC*")[0]

cylinder = CylinderFeature.create_by_arc_height(
    arc=arc,
    height=100,
)

feature = cylinder.commit_feature()
```

Height and diameter accept positive finite values in part units or nonempty NX
formulas. Numeric strings follow the same bounds as numbers. Booleans, empty
strings and non-finite values are rejected before creating the cylinder. NX
evaluates formulas. For example, if the part defines a length named `width`,
the following cylinder stays linked to that expression.

```python
with CylinderFeature.create_by_axis_diameter_height(
    origin, axis, diameter="width / 2", height="width"
) as cylinder:
    feature = cylinder.commit_feature()
```

## Parent Associativity

Use `settings()` to control whether the cylinder origin remains associated with its parent geometry:

```python
cylinder.settings(associate_origin=True)
feature = cylinder.commit_feature()
```

The default is `True`.

## Boolean Operations

Use `boolean()` to combine the cylinder with existing bodies:

```python
import NXOpen

from nxopenkit import CylinderFeature, Part

target_body = Part.get_bodies("TARGET*")[0]

cylinder = CylinderFeature.create_by_axis_diameter_height(
    origin,
    axis,
    50,
    100,
)

cylinder.boolean(
    NXOpen.Features.Feature.BooleanType.Unite,
    [target_body],
)

feature = cylinder.commit_feature()
```

The target argument is a sequence of `Body` wrappers:

- `NXOpen.Features.Feature.BooleanType.Create` — create a separate solid
- `NXOpen.Features.Feature.BooleanType.Unite` — unite with the target bodies
- `NXOpen.Features.Feature.BooleanType.Subtract` — subtract the cylinder from the targets
- `NXOpen.Features.Feature.BooleanType.Intersect` — retain intersecting material

Unite, Subtract, and Intersect require at least one target body.

## Fluent Usage

Configuration methods return the same feature object:

```python
import NXOpen

feature = (
    CylinderFeature.create_by_axis_diameter_height(
        origin,
        axis,
        50,
        100,
    )
    .settings(associate_origin=True)
    .boolean(NXOpen.Features.Feature.BooleanType.Create, [])
    .commit_feature()
)
```

## Accessing the NXOpen Builder

Use `nx_builder` for NXOpen functionality that is not yet wrapped:

```python
nx_builder = cylinder.nx_builder
print(type(nx_builder).__name__)
```

The returned object is `NXOpen.Features.CylinderBuilder`.

## Next Steps

- [Block Feature](block_feature.md)
- [Sphere Feature](sphere_feature.md)
- [Feature Overview](feature_overview.md)


## Feature naming

A newly committed feature receives an available name such as `CYLINDER_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("MOUNTING_BOSS")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
