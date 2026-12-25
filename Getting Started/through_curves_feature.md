# Through Curves Feature

Lofts through at least two ordered curve sections. Each section contains one or more connected curves. Use solid=True for closed profiles suitable for a solid.

## Creation

Open an active NX work part and obtain the required NXOpenKit geometry
wrappers before using the following example.

```python
from nxopenkit import ThroughCurvesFeature

feature = ThroughCurvesFeature([first_section, second_section]).commit_feature()
```

Length values use work-part units. Numerical dimensions accept NX expression
strings where applicable. NX validates the geometric feasibility during commit.

## Fluent settings

```python
feature = (
    ThroughCurvesFeature.create_by_sections(sections, solid=True).settings(preserve_shape=True)
    .commit_feature()
)
```

Settings return the builder for chaining. Tolerances use NX modeling units.
Omitting `solid` preserves the current output type. Pass `solid=False` to switch
to a sheet or `solid=True` to request a solid.
See the settings method docstring for supported options and defaults.

## Alignment and patch matching

Use `alignment` with a `ThroughCurvesFeature.Alignment` value, such as
`PARAMETER`, `ARC_LENGTH`, `SPLINE_POINTS` or `SPINE_CURVE`.
For spine alignment provide `alignment_curve` as a curve list. A
`Direction` wrapper can be supplied as `alignment_direction` for modes that
use a direction.

Set `patch` to `Patch.SINGLE`, `Patch.MULTIPLE` or `Patch.MATCH_STRING`.
`patch_solution` and `patch_surface_file` expose NX's patch solution flag and
surrounding patch filename. NX determines which combinations are valid.
`construction` accepts a `Construction` value. For simple construction,
`section_template` supplies the template curves. `flow` accepts a `Flow` value.
Omitted optional controls retain their current NX values.

See [Studio splines](spline_feature.md) for a four-section control-pole example.

## Naming and editing

The feature receives a unique name and persistent `NXOPENKIT_ID` UUID.
Call `feature.naming("MY_FEATURE")` after committing to name the feature and
all its output entities. Omit the argument for an automatic name. The shared inspection API exposes editable feature expressions and
supported builder settings.

```python
snapshot = ThroughCurvesFeature.get_properties(feature)
schema = ThroughCurvesFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.
