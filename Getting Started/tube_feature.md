# Tube Feature

Creates a tube using outer and inner diameters. An inner diameter of zero creates a solid tube.

## Creation

Open an active NX work part and obtain the required NXOpenKit geometry
wrappers before using the following example.

```python
from nxopenkit import TubeFeature

feature = TubeFeature(path_curves, 10, 6).commit_feature()
```

Length values use work-part units. Numerical dimensions accept NX expression
strings where applicable. NX validates the geometric feasibility during commit.

## Fluent settings

```python
feature = (
    TubeFeature.create_by_path(path, 10, 6).settings(single_segment=True)
    .commit_feature()
)
```

Settings return the builder for chaining. Tolerances use NX modeling units.
See the settings method docstring for supported options and defaults.

## Naming and editing

The feature receives a unique name and persistent `NXOPENKIT_ID` UUID.
Call `feature.naming("MY_FEATURE")` after committing to name the feature and
all its output entities. Omit the argument for an automatic name. The shared inspection API exposes editable feature expressions and
supported builder settings.

```python
snapshot = TubeFeature.get_properties(feature)
schema = TubeFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.
