# Sew Feature

Sews a target sheet and tool sheets whose boundaries meet within the modeling tolerance. A closed shell may be requested as a solid using solid=True.

## Creation

Open an active NX work part and obtain the required NXOpenKit geometry
wrappers before using the following example.

```python
from nxopenkit import SewFeature

feature = SewFeature(target_sheet, [tool_sheet]).commit_feature()
```

Length values use work-part units. Numerical dimensions accept NX expression
strings where applicable. NX validates the geometric feasibility during commit.

## Fluent settings

```python
feature = (
    SewFeature.create_by_sheets(target, tools).settings(solid=True)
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
snapshot = SewFeature.get_properties(feature)
schema = SewFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.
