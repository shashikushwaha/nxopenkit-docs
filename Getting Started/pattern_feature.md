# Pattern Feature

`PatternFeature` repeats existing NXOpenKit `Feature` wrappers in the active
work part. Pass the features returned by `commit_feature()` as a sequence.
Counts include the original feature. Pitch is the spacing between instances.

## Linear

```python
from nxopenkit import PatternFeature, Vector3d

with PatternFeature.create_by_linear(
    [hole_feature], Vector3d(1, 0, 0), count=4, pitch=10
) as pattern:
    feature = pattern.commit_feature()
```

## Linear with a second direction

```python
with PatternFeature.create_by_linear(
    [hole_feature], Vector3d(1, 0, 0), count=4, pitch=10,
    second_direction=Vector3d(0, 1, 0), second_count=3, second_pitch=15,
) as pattern:
    feature = pattern.commit_feature()
```

This uses NX's Linear layout with Direction 2 enabled. The two direction
vectors must be nonzero and nonparallel. Their lengths
are normalized. Distances use the part's units and can be NX expression
strings such as `"pitch_x"`.

## Circular

```python
from nxopenkit import Point3d, Vector3d

with PatternFeature.create_by_circular(
    [hole_feature], Point3d(0, 0, 0), Vector3d(0, 0, 1),
    count=6, angle=60,
) as pattern:
    feature = pattern.commit_feature()
```

The point defines the rotation axis origin. The vector defines its direction.
`angle` is the angular pitch in the part's angular units. For a full circle,
use the number of instances and an appropriate pitch, such as 60 degrees for
six instances.

## Pattern method

The default is `PatternMethod.SIMPLE`. Pass
`method=PatternMethod.VARIATIONAL` for a single input feature when NX needs
to regenerate each instance. Import `PatternMethod` from `nxopenkit`.
Multiple input features require the simple method in this wrapper.

Directions and the circular axis are created from the supplied coordinates.
NX determines whether the patterned geometry can be built in the work part.
The context manager releases the builder when finished.

## Along path

```python
from nxopenkit import PatternFeature, PatternPathOption

with PatternFeature.create_by_along_path(
    [hole_feature], [path_curve], count=4, pitch=10,
    path_option=PatternPathOption.RIGID,
) as pattern:
    feature = pattern.commit_feature()
```

Pass a sequence of connected curve or edge wrappers as the path. Pitch is
arc length in part units and may be an NX expression string. Count includes
the seed. The default path option is `RIGID`. NX also offers `OFFSET` and
`TRANSLATE`, whose validity depends on the path and seed geometry.


## Feature naming

A newly committed feature receives an available name such as `PATTERN_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("HOLE_PATTERN")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
