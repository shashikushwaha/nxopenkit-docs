# Draft Feature

`DraftFeature` supports the four NX draft types. Supply mandatory geometry in
the factory, optionally add selection groups and settings, then commit fluently.
All public geometry inputs use NXOpenKit wrappers.

## Creation modes

| NX type | Class factory | Required inputs |
| --- | --- | --- |
| Face | `create_by_faces` | faces, stationary reference, pull direction, angle |
| Edge | `create_by_edges` | stationary edges, pull direction, angle |
| Tangent | `create_by_tangent_faces` | tangent faces, pull direction, angle |
| PartingEdge | `create_by_parting_edges` | parting edges, stationary reference, pull direction, angle |

Faces use `Face`, edges use `Edge`, references use `Face` or `DatumPlane`, and
pull direction uses a nonzero `Vector3d`. Angles are in degrees and accept
numbers or NX formula strings. NX determines the valid drafted geometry from
the selected entities. Tangent draft requires suitable tangency geometry.

```python
from nxopenkit import DraftFeature, Vector3d

pull = Vector3d(0, 0, 1)

feature = DraftFeature.create_by_faces(
    [side_face], stationary_face, pull, 2,
).commit_feature().naming("SIDE_DRAFT")

feature = DraftFeature.create_by_edges(
    stationary_edges, pull, 2,
).commit_feature()

feature = DraftFeature.create_by_tangent_faces(
    tangent_faces, pull, 2,
).commit_feature()

feature = DraftFeature.create_by_parting_edges(
    parting_edges, stationary_face, pull, 2,
).commit_feature()
```

The original `DraftFeature(faces, stationary, pull_direction, angle)` constructor
continues to create face draft from a stationary reference.

## Faces and edges to draft

Use `faces_to_draft(faces, angle, second_angle=None)` to **append** another
face/angle group in Face or Tangent mode. It does not replace the initial group.
Use `edges_to_draft(edges, angle)` to append groups in Edge or PartingEdge mode.
Each method returns the builder. Do not add the same geometry to conflicting
groups; NX validates the resulting selections at commit.

```python
feature = (
    DraftFeature.create_by_faces([first_face], stationary_face, pull, 2)
    .faces_to_draft([second_face], 3)
    .settings(method=DraftFeature.Method.TRUE_DRAFT)
    .commit_feature()
)
```

## Face reference methods

`create_by_faces` also accepts these keyword arguments.

| Argument | Default | Meaning |
| --- | --- | --- |
| `reference_method` | `DraftFeature.ReferenceMethod.STATIONARY_FACE` | Stationary, parting or combined reference method |
| `parting` | `None` | Additional `Face` or `DatumPlane` for combined references |
| `second_angle` | `None` | Angle below a parting reference; defaults to the first angle |

For `PARTING_FACE`, pass the parting face or datum plane as the `stationary`
argument. For `STATIONARY_AND_PARTING_FACE`, pass both `stationary` and `parting`.
Both-sided reference modes use NX's two-expression face-set data.

```python
feature = (
    DraftFeature.create_by_faces(
        [side_face], middle_plane, pull, 2,
        reference_method=DraftFeature.ReferenceMethod.PARTING_FACE,
        second_angle=3,
    )
    .settings(draft_both_sides=True)
    .commit_feature()
)
```

## Settings

`settings()` returns the builder and applies all supplied/default values.
Calling it with no arguments selects Isocline, false Boolean options and the
tolerances below. If it is not called, creation uses the shared builder's
modeling tolerances and native option defaults.

| Argument | Type | Default | Purpose |
| --- | --- | --- | --- |
| `method` | `DraftFeature.Method` | `ISOCLINE` | Choose `ISOCLINE` or `TRUE_DRAFT` |
| `draft_all_instances` | `bool` | `False` | Request drafting all applicable instances |
| `draft_both_sides` | `bool` | `False` | Draft on both sides of a parting reference |
| `symmetric_angle` | `bool` | `False` | Use symmetric angles when drafting both sides |
| `distance_tolerance` | `float` | `0.01` | Positive distance tolerance in part units |
| `angle_tolerance` | `float` | `0.1` | Positive angular tolerance in degrees |

Both-sided/symmetric options require Face mode with a parting reference.
Symmetric angles also require `draft_both_sides=True`. Native NX can reject
`draft_all_instances=True` for geometry where that option is unavailable; this
was observed on the unpatterned block test fixture. The error is propagated.

## Validation and lifecycle

Empty selections, wrong wrapper types, zero pull vectors, booleans used as
numbers, non-finite values, and empty formulas are rejected. Numeric draft
angles must be nonzero and strictly between -90 and 90 degrees. Formula-dependent
geometry is validated by NX. Invalid types raise `TypeError`; invalid values or
inconsistent option combinations raise `ValueError`.

Use `nx_builder` for explicit access to the active native DraftBuilder. It raises
`RuntimeError` after commit or closure. Shared commit handling releases the
builder and rolls back failed commits. Use a context manager for multiple
configuration steps that could fail before commit.

## Naming and inspection

Call `feature.naming("MY_DRAFT")` on the committed feature to rename its outputs
while retaining their IDs. `DraftFeature.get_properties(feature)` and
`get_schema(feature)` expose actual draft expressions, tolerances and the native
all-instances setting. Changing draft mode, geometry groups or reference methods
through JSON is not supported.

The wrapper follows the native [NX DraftBuilder API](https://www.ugapi.com/doc/NXOpen/a02788.html).
See [Feature Overview](feature_overview.md) for inspection, editing and rollback.
