# Offset Curve in Face Feature

`OffsetCurveInFaceFeature` offsets curves on a support face. Supply the
face, curves and offset when you create the builder.

| Factory | Required offset input |
| --- | --- |
| `create_by_curves(face, curves, offset)` | One signed distance in work-part units or an NX expression. |
| `create_by_variable_offsets(face, curves, offsets)` | At least two curves and one distance or expression per curve. |
| `create_by_through_point(face, curves, point)` | A wrapped `Point` on the support face. |

The constructor also accepts `offset_type` from `OffsetCurveInFaceFeature.Type`.
It defaults to `CONSTANT`. Use `reverse_offset=True` for a constant or variable
offset. A through-point offset rejects this option.

## Direction and Method

```python
from nxopenkit import OffsetCurveInFaceFeature

with OffsetCurveInFaceFeature.create_by_curves(face, curves, 5) as builder:
    builder.direction_and_method(
        direction=OffsetCurveInFaceFeature.DirectionMode.NORMAL_TO_CURVE,
        method=OffsetCurveInFaceFeature.OffsetMethod.CHORDAL,
    )
    builder.trim_and_extend_offset_curves(
        trim_to_each_other_within_section=True,
        extend_to_each_other_within_section=True,
        remove_self_intersections_within_offset_curve=True,
    )
    feature = builder.settings(tolerance=0.001).commit_feature()
```

Use the typed enums for both choices. `NORMAL_TO_VECTOR` also requires
a wrapped `Direction` as `vector`. The default method is `ARCLENGTH`.
Other methods include `CHORDAL`, `GEODESIC`, `TANGENTIAL` and `PROJECT_DISTANCE`.

## Fillet Sharp Corner

Call `fillet_sharp_corner()` before committing. For example, use
`builder.fillet_sharp_corner(fillet_type=OffsetCurveInFaceFeature.FilletType.BEST_FIT, radius=1)`.
`NO_FILLET` accepts neither a radius nor a direction. All enabled modes
require a positive radius. `VECTOR` and `PROJECTED_VECTOR` also require a
wrapped `Direction` as `direction`.

## Trim and Extend Offset Curves

The six switches in `trim_and_extend_offset_curves()` default to `False`.
In addition to the three shown above, use `trim_to_face_edges`,
`extend_to_face_edges` and `split_curve_at_face_boundary` to control
how curves meet face boundaries.

## Settings and advanced curve fit

`settings()` defaults to `associative=True`, `tolerance=0.001` in work-part
units and `angular_tolerance=0.001` degrees. Configure fitting independently
with `advanced_curve_fit()` on builders exposing `CurveFitData`.

```python
from nxopenkit import AdvancedCurveFit, OffsetCurveInFaceFeature

fit = AdvancedCurveFit(
    method=AdvancedCurveFit.Method.DEGREE_AND_SEGMENTS,
    join_method=AdvancedCurveFit.JoinMethod.CUBIC,
    degree=3, segments=2, align_shape=True,
)
with OffsetCurveInFaceFeature.create_by_curves(face, curves, 5) as builder:
    feature = builder.advanced_curve_fit(fit).commit_feature()
```

The default fitting tolerances are 0.001 for both distance and angle.
Pass `AdvancedCurveFit(enabled=False)` to disable advanced fitting.
