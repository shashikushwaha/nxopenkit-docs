# Hole Feature

`HoleFeature` creates hole packages in the active NX work part. It supports simple, counterbored and countersunk holes, with one or more point locations.

Open the intended part in NX first. Supply a `Body` wrapper for the target and `Point` wrappers located on the intended entry face. Replace the example body name and coordinates with values from your model.

```python
from nxopenkit import HoleFeature, Part, Point

body = Part.get_bodies("TARGET*")[0]
entry_point = Point.create_from_coordinates(10, 20, 30)
```

Dimensions use the active part's units. Dimensions can also be NX expression strings, such as `"hole_diameter"`, when those expressions exist in the part. Angles are in degrees.

## Simple hole

Provide a depth for a blind hole and omit it for a through-body hole.
The examples are alternatives. Choose locations that fit your model before running them.

```python
blind = HoleFeature.create_simple(body, [entry_point], diameter=8, depth=20)
feature = blind.commit_feature()
```

For a through-body hole at another point

```python
other_point = Point.create_from_coordinates(25, 20, 30)
through = HoleFeature.create_simple(body, [other_point], diameter=8)
feature = through.commit_feature()
```

Pass multiple points in the position list to create holes in the same package.

## Counterbore

A counterbore adds a cylindrical recess. Specify the main hole diameter, recess diameter and recess depth. The optional `depth` controls the main hole depth.

```python
hole = HoleFeature.create_counterbore(
    body, [entry_point], diameter=8, recess_diameter=14, recess_depth=5, depth=20,
)
feature = hole.commit_feature()
```

## Countersink

A countersink adds a conical recess. Supply the recess diameter and included angle.

```python
hole = HoleFeature.create_countersink(
    body, [entry_point], diameter=8, recess_diameter=14, angle=90, depth=20,
)
feature = hole.commit_feature()
```

## Boolean targets and settings

The target body is set when the hole is created. Use `boolean()` to change the NX Boolean operation or target bodies before committing. A hole normally uses Subtract.

```python
from nxopenkit.core import BooleanType

feature = (
    HoleFeature.create_simple(body, [entry_point], diameter=8, depth=20)
    .boolean(BooleanType.Subtract, [body])
    .settings(tolerance=0.01, tip_angle=118)
    .commit_feature()
)
```

`settings()` accepts an optional positive modeling tolerance and an optional drill tip angle. Omitted settings retain their current values. `boolean()` and `settings()` return the same builder for chaining.

## Native NX builder

For additional NX options, access `nx_builder` before committing

```python
hole = HoleFeature.create_simple(body, [entry_point], diameter=8, depth=20)
nx_builder = hole.nx_builder
feature = hole.commit_feature()
```

`commit_feature()` returns a `Feature` wrapper. Use `feature.to_nx` to access the committed NX object. The native builder is released after commit. If you abandon a builder, call `destroy()` or use a `with` statement to release it.

See [Feature Overview](feature_overview.md) for the general feature workflow.


## Feature naming

A newly committed feature receives an available name such as `HOLE_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("MOUNTING_HOLE")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
