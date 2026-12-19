[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/Getting%20Started/feature_overview.md)

# Feature Overview

NXOpenKit provides feature-specific classes for creating and configuring NX modeling features. Each feature class wraps the corresponding NXOpen builder and exposes the native object when needed.

Feature creation follows this workflow:

1. Create a feature with a `create_*` class method or constructor.
2. Configure optional groups, such as settings, limits, Boolean operations, or offsets.
3. Commit the feature with `commit_feature()`.
4. Optionally access the underlying NXOpen builder through `nx_builder`.

## Feature Workflow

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

Every NXOpenKit feature wrapper exposes an `nx_builder` property that returns the underlying NXOpen builder:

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
