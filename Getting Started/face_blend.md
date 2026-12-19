# Face Blend Feature

`FaceBlendFeature` creates a blend in the active NX work part. Select NXOpenKit
face, edge, curve and point wrappers from your model. Dimensions use the part's
units. Numeric values and NX expression strings are accepted for radius and
section dimensions.

## Two faces, three faces and edges

```python
from nxopenkit import FaceBlendFeature, Part

first = Part.get_faces("FIRST_FACE*")
second = Part.get_faces("SECOND_FACE*")
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    # Adjust the directions to suit the selected faces and intended blend.
    blend.settings(reverse_first=True, reverse_second=True)
    feature = blend.commit_feature()
```

For three-face blends, provide the middle face set between the first and second
sets. Each argument is a nonempty list of faces.

```python
with FaceBlendFeature.create_by_three_faces(first, middle, second, radius=3) as blend:
    feature = blend.commit_feature()
```

To define the blend from an edge chain, use
`FaceBlendFeature.create_by_edges(edges, radius=3)`.

## Construction and section

Choose rolling-ball or swept construction with `blend_type()`. The width
methods are `Width.NATURALLY_VARYING`, `Width.FORCED_CONSTANT` and
`Width.TWO_CONSTRAINT_CURVES`. For the last option, provide the two constraint
curves or edges with `constraint_edges()`.

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.blend_type(FaceBlendFeature.Type.SWEPT)
    blend.spine(spine_edges, help_location)  # help_location is a Point3d
    feature = blend.commit_feature()
```

Circular sections support constant radius and linear or cubic radius laws.

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.radius_law(3, 5, law=FaceBlendFeature.Law.CUBIC)
    feature = blend.commit_feature()
```

For conic and curvature-continuous sections, specify offsets and optional
shape parameters. Available sections are `CONIC`, `CONIC_SYMMETRIC`,
`CURVATURE_SYMMETRIC` and `CURVATURE_ASYMMETRIC`.

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.conic(3, 4, rho=0.5, section=FaceBlendFeature.Section.CONIC)
    blend.conic_law(FaceBlendFeature.Quantity.FIRST_OFFSET, 3, 5)
    feature = blend.commit_feature()
```

The available law quantities are `FIRST_OFFSET`, `SECOND_OFFSET`, `RHO`,
`DEPTH` and `SHAPE_SKEW`. Set `rho_type=FaceBlendFeature.Rho.RELATIVE` to
use relative rho. NX checks which section parameters are valid for the chosen
section and geometry.

For advanced symmetric conics, choose a `method` from
`FaceBlendFeature.ConicMethod`. Set `auto_ellipse=True` to calculate rho
automatically. For circular tangency control, select the tangency geometry and
call `circular_tangency()`.

## Limits and settings

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.settings(tolerance=0.01, trim=FaceBlendFeature.Trim.ALL,
                   overflow=FaceBlendFeature.Overflow.NOTCH,
                   reverse_first=False, add_tangent_faces=True)
    blend.limit_faces(start=start_faces, end=end_faces, reverse_end=True)
    feature = blend.commit_feature()
```

Trimming options are `ALL`, `SHORT`, `LONG` and `NONE`. Other settings
include `reverse_second`, `reverse_third`, `remove_self_intersections`,
`sew`, `trim_input_faces`, `isoparameter_oriented`,
`propagate_past_sharp_edges`, `propagation_angle`, `project_to_second_wall`,
`cliff_project_onto_second_wall`, `trim_long_input_faces`, `start_cap` and
`end_cap`.

Face normal directions depend on the model and the intended side of the
blend. If NX reports that the normal directions do not work with the blend
size, check `reverse_first` and `reverse_second` in the NX preview.
The block tests reverse both directions for their convex corner.

Use `limit_points(start=point, end=point)` for point limits,
`help_point(point)` to choose a solution, `tangency_edges(edges_or_curves)`
or `tangent_face(face)` for tangency, and `coincident_edges(edges)` for
cliff blends. Points in these methods are NXOpenKit `Point` wrappers.
Use `limit_planes(start_origin, start_normal, end_origin, end_normal)` with
`Point3d` origins and `Vector3d` normals for plane limits.
Omitted settings retain the NX defaults.

## Cleanup

`commit_feature()` returns a `Feature` wrapper and releases the builder.
The context manager also releases an uncommitted builder. NX determines
whether the selected geometry and option combination can be blended.
