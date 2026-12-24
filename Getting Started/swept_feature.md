# Swept Feature

Sweeps one profile along a connected guide chain. Profile and guide orientation determine the result.

## Creation

Open an active NX work part and obtain the required NXOpenKit geometry
wrappers before using the following example.

```python
from nxopenkit import SweptFeature

feature = SweptFeature(profile_curves, guide_curves).commit_feature()
```

Length values use work-part units. Numerical dimensions accept NX expression
strings where applicable. NX validates the geometric feasibility during commit.

## Fluent settings

```python
feature = (
    SweptFeature.create_by_profile_and_guide(profile, guide).settings(interpolation=SweptFeature.Interpolation.LINEAR)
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
snapshot = SweptFeature.get_properties(feature)
schema = SweptFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.


## Variable sweep

Use multiple ordered sections and guide chains when the profile varies
along the sweep.

```python
feature = SweptFeature.create_by_sections_and_guides(
    [first_section, second_section], [guide_chain]
).settings().commit_feature()
```

Each section and guide is a connected list of curve wrappers. NX checks
that the section and guide geometry is compatible.
