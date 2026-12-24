# Thread Feature

Configures a manual or standard-table thread using a cylindrical face, start face, major diameter, minor diameter, pitch and length. Symbolic threads are the default. Use detailed=True for modeled threads, and reverse_direction=True when the thread extends opposite the inferred direction. Use internal=True for an internal thread. The angle is in degrees. The selected cylindrical face determines the actual shaft or tap-drill diameter.

## Creation

Open an active NX work part and obtain the required NXOpenKit geometry
wrappers before using the following example.

```python
from nxopenkit import ThreadFeature

feature = ThreadFeature(
    cylindrical_face, start_face, 10, 8.5, 1.5, 15,
    detailed=True, reverse_direction=True,
).commit_feature()
```

Length values use work-part units. Numerical dimensions accept NX expression
strings where applicable. NX validates the geometric feasibility during commit.

## Fluent settings

```python
feature = (
    ThreadFeature.create_by_diameters(face, start_face, 10, 8.5, 1.5, 15).settings(detailed=True)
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
snapshot = ThreadFeature.get_properties(feature)
schema = ThreadFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.


For a standard-table thread, supply the name and size from the installed NX
thread table, and omit the manual diameters and pitch.

```python
builder = ThreadFeature(cylindrical_face, start_face, length=15,
                        standard="Metric Coarse", thread_size="M10 x 1.5")
```

Thread creation depends on the native NX thread implementation and table
availability. Both manual symbolic and detailed external threads were verified with reverse_direction=True for a top start face in the installed NX environment. Standard-table symbolic mode reported native thread-depth or diameter validation errors in that environment. Internal-thread mode still requires integration verification.
