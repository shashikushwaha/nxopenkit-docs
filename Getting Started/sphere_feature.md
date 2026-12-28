[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/Getting%20Started/sphere_feature.md)

# Sphere Feature

Before running these examples, open or create an NX part and make sure it is the active work part. Replace example names such as `SPHERE_ARC*` or `TARGET*` with objects in your model.

`SphereFeature` creates spherical solid features in the active NX work part. It supports two construction methods:

- Center point and diameter
- Existing arc

```python
from nxopenkit import SphereFeature
```

## Create by Center Point and Diameter

Use `create_by_center_point_diameter()` to create a sphere from its center and
diameter. Supply a positive finite diameter in part units or a nonempty NX
formula. Numeric strings follow the same bounds as numbers.

```python
from nxopenkit import Point, SphereFeature

center = Point.create_from_coordinates(0, 0, 0)

sphere = SphereFeature.create_by_center_point_diameter(
    center_point=center,
    diameter=50,
)

feature = sphere.commit_feature()
```

For a radius-based workflow, convert the desired radius to diameter:

```python
radius = 25
sphere = SphereFeature.create_by_center_point_diameter(
    center,
    radius * 2,
)
```

## Create from an Arc

Use `create_by_arc()` when the sphere should be created from an existing arc:

```python
from nxopenkit import Part, SphereFeature

arc = Part.get_curves("SPHERE_ARC*")[0]

sphere = SphereFeature.create_by_arc(arc)
feature = sphere.commit_feature()
```

## Parent Associativity

Use `settings()` to control associativity:

```python
sphere.settings(associate_origin=True)
feature = sphere.commit_feature()
```

The default is `True`.

## Boolean Operations

Use `boolean()` to unite, subtract, or intersect the sphere with another body:

```python
import NXOpen

from nxopenkit import Part, SphereFeature

target_body = Part.get_bodies("TARGET*")[0]

sphere = SphereFeature.create_by_center_point_diameter(
    center,
    50,
)

sphere.boolean(
    NXOpen.Features.Feature.BooleanType.Unite,
    [target_body],
)

feature = sphere.commit_feature()
```

Target bodies are required for Unite, Subtract, and Intersect. An empty target list can be used with Create.

## Accessing the NXOpen Builder

```python
nx_builder = sphere.nx_builder
print(type(nx_builder).__name__)
```

The returned object is `NXOpen.Features.SphereBuilder`.

## Next Steps

- [Cylinder Feature](cylinder_feature.md)
- [Boolean Feature](boolean_feature.md)
- [Feature Overview](feature_overview.md)

Name patterns such as `SPHERE_ARC*` and `TARGET*` are illustrative. Replace them with names that exist in your NX part.


## Feature naming

A newly committed feature receives an available name such as `SPHERE_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("BALL")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
