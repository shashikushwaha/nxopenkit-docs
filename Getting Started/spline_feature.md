# Studio splines

Use `SplineFeature.create_by_poles` for a control-pole B-spline. The interior
poles generally do not lie on the curve. Use `create_through_points` when the
curve must interpolate the supplied points.

```python
from nxopenkit import Point3d, SplineFeature, ThroughCurvesFeature

sections = []
for z in (0, 10, 20, 30):
    poles = [Point3d(0, 0, z), Point3d(10, 4, z),
             Point3d(20, 4, z), Point3d(30, 0, z)]
    with SplineFeature.create_by_poles(poles, degree=3, single_segment=True) as builder:
        spline = builder.commit_feature()
    sections.append(spline.get_curves())

with ThroughCurvesFeature.create_by_sections(sections) as loft:
    surface = loft.settings(
        alignment=ThroughCurvesFeature.Alignment.PARAMETER,
        patch=ThroughCurvesFeature.Patch.SINGLE,
        preserve_shape=True,
    ).commit_feature()
```

Coordinates use work-part length units. Degree must be 1–24 and less than the
number of supplied points. `periodic` requests a periodic spline. Pole splines
accept an optional nondecreasing `knots` sequence. Through-point splines accept
strictly increasing `parameters`. Nonperiodic knots must contain
`point_count + degree + 1` values. Parameters must match the number of defining
points, with one additional closing parameter accepted for periodic splines.
NX validates periodic knot conventions and geometric feasibility. The builder creates associative point references in the
work part.

Both factories return a builder. Commit with `commit_feature()`, then obtain
the curve with `feature.get_curves()`. The active native builder is available
through `nx_builder` until closure.
